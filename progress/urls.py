from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserProgressViewSet,UserPerformanceView
from . import views

router = DefaultRouter()

router.register(r'progress', UserProgressViewSet)

urlpatterns = router.urls

urlpatterns = [
    
    path('performance/', UserPerformanceView.as_view(), name='user-performance'),
    path('dashboard/', views.dashboard, name='dashboard'),
   
    
]


