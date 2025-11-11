from rest_framework import serializers
from .models import Course,Lesson,LessonProgress

class LessonSerializer(serializers.ModelSerializer):
    
    class Meta:
        
        model=Lesson
        
        fields=['id','title','content','video_url','order']
        
        
class CourseSerializer(serializers.ModelSerializer):
     
    # lessons are shown but not required while creating
    lessons = LessonSerializer(many=True, read_only=True)
      
    class Meta:
            
        model=Course
        
        fields=['id','title','description','instructor','created_at','lessons']
        
        read_only_fields=['instructor']


        
class LessonProgressSerializer(serializers.ModelSerializer):
    
    lesson_title = serializers.CharField(source='lesson.title', read_only=True)

    class Meta:
        
        model = LessonProgress
        
        fields = ['id', 'lesson', 'lesson_title', 'completed', 'completed_at']