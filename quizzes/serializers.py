from rest_framework import serializers
from .models import Quiz,Question,QuizAttempt

class QuestionSerializer(serializers.ModelSerializer):
    
    class Meta:
        
        model=Question
        
        fields=['id','text','option_a','option_b','option_c','option_d']
        
class QuizSerializer(serializers.ModelSerializer):
    
    questions=QuestionSerializer(many=True,read_only=True)
    
    course_title=serializers.CharField(source='course.title',read_only=True)
    
    
    class Meta:
        
        model=Quiz
        
        fields=['id','title','description','course_title','created_at','questions']
        

class QuizAttemptSerializer(serializers.ModelSerializer):
    
    quiz_title=serializers.CharField(source='quiz.title',read_only=True)
    
    class Meta:
        
        model=QuizAttempt
        
        fields=['id','quiz','quiz_title','score','completed_at']
        
        