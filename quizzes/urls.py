from django.urls import path,include
from rest_framework.routers import DefaultRouter
from quizzes.views import QuizViewSet,QuestionViewSet,QuizAttemptViewSet,quiz_view,quiz_result

router=DefaultRouter()

router.register('quizzes',QuizViewSet)
router.register('questions',QuestionViewSet)
router.register('attempts',QuizAttemptViewSet)

urlpatterns = [
    
    path('',include(router.urls)),
    
]


