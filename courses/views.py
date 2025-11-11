from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets,permissions
from .models import Course,Lesson,LessonProgress
from courses.serializers import LessonSerializer,CourseSerializer,LessonProgressSerializer
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.decorators import login_required

# Create your views here.

class CourseViewSet(viewsets.ModelViewSet):
    
    queryset=Course.objects.all()
    
    serializer_class=CourseSerializer
    
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        
        serializer.save(instructor=self.request.user)
        
    def get_permissions(self):
        
        if self.action in ['create','update','destroy']:
            
            return [permissions.IsAuthenticated()]
        
        return [permissions.AllowAny()]

class LessonViewSet(viewsets.ModelViewSet):
    
    queryset=Lesson.objects.all()
    
    serializer_class=LessonSerializer
    
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]
        
    def perform_create(self, serializer):
        
        course_id = self.request.data.get('course')
        
        course = Course.objects.get(id=course_id)
        
        serializer.save(course=course)

    


class LessonProgressViewSet(viewsets.ModelViewSet):
    
    queryset = LessonProgress.objects.all()
    
    serializer_class = LessonProgressSerializer
    
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        
        return LessonProgress.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        
        lesson_id = self.request.data.get('lesson')
        
        lesson = Lesson.objects.get(id=lesson_id)
        
        serializer.save(user=self.request.user, lesson=lesson, completed=True)
        
        
class CourseProgressView(APIView):
    
    permission_classes = [IsAuthenticated]

    def get(self, request, course_id):
        
        lessons = Lesson.objects.filter(course_id=course_id)
        
        total_lessons = lessons.count()
        
        completed_lessons = LessonProgress.objects.filter(user=request.user, lesson__in=lessons, completed=True).count()

        progress_percentage = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0

        return Response({
            "course_id": course_id,
            "total_lessons": total_lessons,
            "completed_lessons": completed_lessons,
            "progress_percentage": round(progress_percentage, 2)
        })
        
@login_required
def course_list(request):
    
    courses = Course.objects.all()
    
    return render(request, 'courses/course_list.html', {'courses': courses})


@login_required
def course_detail(request, course_id):
    
    course = get_object_or_404(Course, id=course_id)
    
    return render(request, 'course_detail.html', {'course': course})