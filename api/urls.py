from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_routes),
    path('students/', views.get_students),
    path('ongoing-courses/', views.get_ongoing_courses),
    path('student-details/', views.student_details),
    path('student-average/', views.student_average_grade),
    path('student-ongoing/', views.student_ongoing_courses),
    path('student-completed/', views.student_completed_courses),
    path('course-grade/', views.course_grade),
]