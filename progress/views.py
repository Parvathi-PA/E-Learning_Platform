from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import UserProgress
from .serializers import UserProgressSerializer
from django.db import models
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from quizzes.models import QuizAttempt, Quiz
from courses.models import Course
from django.shortcuts import redirect,render



class UserProgressViewSet(viewsets.ModelViewSet):
    
    queryset = UserProgress.objects.all()
    
    serializer_class = UserProgressSerializer
    
    permission_classes = [permissions.IsAuthenticated]
    
    


class UserPerformanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Get user’s quiz attempts
        attempts = QuizAttempt.objects.filter(user=user)
        total_attempts = attempts.count()

        # Average score
        avg_score = attempts.aggregate(models.Avg('score'))['score__avg'] or 0

        # Distinct courses attempted
        course_ids = Quiz.objects.filter(id__in=attempts.values('quiz')).values_list('course_id', flat=True).distinct()
        total_courses = Course.objects.count()
        completed_courses = len(course_ids)

        completion_percentage = (completed_courses / total_courses) * 100 if total_courses > 0 else 0

        data = {
            "total_quizzes_attempted": total_attempts,
            "average_score": round(avg_score, 2),
            "completed_courses": completed_courses,
            "course_completion_percentage": round(completion_percentage, 2)
        }
        return Response(data)


from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes

@api_view(['GET'])

@permission_classes([IsAuthenticated])

def dashboard(request):
    
    if not request.user.is_authenticated:
        
        return redirect('login')
    
    courses = Course.objects.all()
    
    attempts = QuizAttempt.objects.filter(user=request.user)
    
    return render(request, 'dashboard.html', {'courses': courses, 'attempts': attempts})