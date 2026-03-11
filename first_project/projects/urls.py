from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProjectListView.as_view(), name='project_list'),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('project/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('project/<int:project_id>/add_notebook/', views.NotebookCreateView.as_view(), name='add_notebook'),
    path('project/<int:project_id>/collaborate/', views.CollaborationRequestView.as_view(), name='collaborate'),
    path('project/<int:project_id>/rate/', views.RatingCreateView.as_view(), name='rate_project'),
]