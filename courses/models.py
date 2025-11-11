from django.db import models
from django.conf import settings

# Create your models here.

User=settings.AUTH_USER_MODEL

class Course(models.Model):
    
    instructor=models.ForeignKey(User,on_delete=models.CASCADE,related_name='courses')
    
    title=models.CharField(max_length=200)
    
    description=models.TextField()
    
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Lesson(models.Model):
    
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name='lessons')
    
    title=models.CharField(max_length=200)
    
    content=models.TextField()
    
    video_url=models.URLField(blank=True,null=True)
    
    order=models.PositiveIntegerField(default=0)
    
    def __str__(self) -> str:
        return f"{self.course.title} - {self.title}"



class LessonProgress(models.Model):
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lesson_progress')
    
    lesson = models.ForeignKey('Lesson', on_delete=models.CASCADE, related_name='progress')
    
    completed = models.BooleanField(default=False)
    
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        
        unique_together = ('user', 'lesson')

    def __str__(self):
        
        return f"{self.user} - {self.lesson.title} ({'Done' if self.completed else 'Pending'})"    