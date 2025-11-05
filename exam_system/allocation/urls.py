from django.urls import path
from . import views

urlpatterns = [
    path('allocate/', views.allocate_seats_view, name='allocate_seats'),
    path('list/', views.allocation_list, name='allocation_list'),
    path('report/<int:exam_id>/', views.generate_report, name='generate_report'),
]