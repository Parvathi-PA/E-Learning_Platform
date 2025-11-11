from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework import serializers
from .models import Quiz, Question, QuizAttempt,Course
from .serializers import QuizSerializer, QuestionSerializer, QuizAttemptSerializer
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required


class QuizViewSet(viewsets.ModelViewSet):
    
    queryset = Quiz.objects.all()
    
    serializer_class = QuizSerializer
    
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        
        course_id = self.request.data.get('course')
        
        course = Course.objects.get(id=course_id)
        
        serializer.save(course=course)

    def get_permissions(self):
        
        if self.action in ['create', 'update', 'destroy']:
            
            return [permissions.IsAuthenticated()]
        
        return [permissions.AllowAny()]


class QuestionViewSet(viewsets.ModelViewSet):
    
    queryset = Question.objects.all()
    
    serializer_class = QuestionSerializer
    
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        
        quiz_id = self.request.data.get('quiz')

        try:
            quiz = Quiz.objects.get(id=quiz_id)
            
        except Quiz.DoesNotExist:
            
            raise serializers.ValidationError({"quiz": "Quiz not found with this ID."})

        serializer.save(quiz=quiz)

    


class QuizAttemptViewSet(viewsets.ModelViewSet):
    
    queryset = QuizAttempt.objects.all()
    
    serializer_class = QuizAttemptSerializer
    
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        
        quiz_id = request.data.get('quiz')
        
        answers = request.data.get('answers', {}) 
        
        quiz = get_object_or_404(Quiz,id=quiz_id)

        total = quiz.questions.count()
        
        correct = 0

        for question in quiz.questions.all():
            
            if str(question.id) in answers and answers[str(question.id)] == question.correct_answer:
                correct += 1

        score = (correct / total) * 100 if total > 0 else 0
        
        attempt = QuizAttempt.objects.create(user=request.user, quiz=quiz, score=score)

        serializer = self.get_serializer(attempt)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)



@login_required
def quiz_view(request, course_id):
    
    quiz = Quiz.objects.filter(course_id=course_id).first()
    
    return render(request, 'quizzes/quiz_detail.html', {'quiz': quiz})

@login_required
def quiz_result(request, quiz_id):
    
    score = 85 
    return render(request, 'quizzes/quiz_result.html', {'score': score})
