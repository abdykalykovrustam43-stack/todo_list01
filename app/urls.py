from django.urls import path

from .views import TaskListCreateView, TaskDetailView, ProfileView, todo_page

urlpatterns = [
    path('', todo_page),
    path('tasks/', TaskListCreateView.as_view()),
    path('tasks/<int:pk>/', TaskDetailView.as_view()),
    path('task/<int:pk>/',TaskDetailView.as_view()),
    path('user/', ProfileView.as_view()),


]


