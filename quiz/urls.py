from django.urls import path
from . import views

urlpatterns = [
    path('', views.start_quiz, name='start_quiz'),
    path('quiz/', views.quiz_view, name='quiz_view'),
    path('quiz/submit/', views.submit_quiz, name='submit_quiz'),
    path('quiz/reset/', views.reset_quiz, name='reset_quiz'),
    path('resultado/', views.result_view, name='result_view'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
