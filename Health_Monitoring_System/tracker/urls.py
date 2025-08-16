from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    path('', views.pregnancy_list, name='pregnancy_list'),
    path('pregnancy/new/', views.pregnancy_create, name='pregnancy_create'),
    path('anc-visit/new/', views.anc_visit_create, name='anc_visit_create'),
    path('anc-visits/', views.anc_visit_list, name='anc_visit_list'),

    path('medical-record/<int:pk>/add/', views.medical_record_create, name='medical_record_create'),
    path('pregnancy/<int:pk>/', views.pregnancy_detail, name='pregnancy_detail'),  # <-- ADD THIS
    path('pregnancy/<int:pk>/edit/', views.pregnancy_update, name='pregnancy_update'),
    path('pregnancy/<int:pk>/delete/', views.pregnancy_delete, name='pregnancy_delete'),
    
    path('anc/<int:pk>/', views.anc_visit_detail, name='anc_visit_detail'),
    path('anc/<int:pk>/update/', views.anc_visit_update, name='anc_visit_update'),
    path('anc/<int:pk>/delete/', views.anc_visit_delete, name='anc_visit_delete'),
    
    path('deliveries/', views.delivery_list, name='delivery_list'),
    
]
