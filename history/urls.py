from django.urls import path
from . import views

app_name = 'history'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('hoc-tap/', views.LessonListView.as_view(), name='lesson_list'),
    path('bai-hoc/<slug:dynasty_slug>/', views.LessonDetailView.as_view(), name='lesson_detail'),
    # Có thể thêm URL xử lý submit quiz
    path('quiz-submit/<int:lesson_id>/', views.quiz_submit, name='quiz_submit'),
]