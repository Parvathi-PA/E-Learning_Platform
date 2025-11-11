from django.db import models
from django.conf import settings
from courses.models import Course

# Create your models here.

User=settings.AUTH_USER_MODEL


class Quiz(models.Model):
    
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name='quizzes')
    
    title=models.CharField(max_length=200)
    
    description=models.TextField(blank=True,null=True)
    
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self) -> str:
        return f"{self.course.title} - {self.title}"
    
class Question(models.Model):
    
    quiz=models.ForeignKey(Quiz,on_delete=models.CASCADE,related_name='questions')
    
    text=models.CharField(max_length=300)
    
    option_a=models.CharField(max_length=150)
    
    option_b=models.CharField(max_length=150)
    
    option_c=models.CharField(max_length=150)
    
    option_d=models.CharField(max_length=150)
    
    correct_answer=models.CharField(max_length=1,choices=[
        
        ('A','A'),
        ('B','B'),
        ('C','C'),
        ('D','D'),
    ])
    
    def __str__(self):
        return self.text
    
class QuizAttempt(models.Model):
    
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='quiz_attempts')
    
    quiz=models.ForeignKey(Quiz,on_delete=models.CASCADE)
    
    score=models.FloatField(default=0)
    
    completed_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self) -> str:
        return f"{self.user} - {self.quiz.title} ({self.score})"
         