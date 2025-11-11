from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet,LessonViewSet,LessonProgressViewSet,CourseProgressView
from . import views

router=DefaultRouter()

router.register('courses',CourseViewSet)

router.register('lessons',LessonViewSet)

router.register('progress', LessonProgressViewSet, basename='lesson-progress')

urlpatterns = router.urls

urlpatterns = [
    
    path('',include(router.urls)),
    path('courses/<int:course_id>/progress/', CourseProgressView.as_view(), name='course-progress'),
    
    
    
    
]
