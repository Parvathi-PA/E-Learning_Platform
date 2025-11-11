from django.db import models
from django.contrib.auth import get_user_model
from courses.models import Course,Lesson
from quizzes.models import Quiz

# Create your models here.


User=get_user_model()

class UserProgress(models.Model):
    
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    
    completed_lessons=models.ManyToManyField(Lesson,blank=True)
    
    completed_quizzes=models.ManyToManyField(Quiz,blank=True)
    
    total_score=models.FloatField(default=0.0)
    
    def __str__(self) -> str:
        return f"{self.user.username} progress in {self.course.title}"
    
    