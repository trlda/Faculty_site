from django.urls import path

from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('programs/', views.programs, name='programs'),
    path('departments/', views.departments, name='departments'),
    path('program/<int:id>/', views.program_detail, name='program_detail'),
    path('department/<int:id>/', views.department_detail, name='department_detail')
]