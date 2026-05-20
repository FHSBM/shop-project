from django.urls import path
from . import views

urlpatterns = [

    path('', views.add_customer),

    path('customers/', views.show_customers),

    path('edit/<int:id>/', views.edit_customer),

    path('delete/<int:id>/', views.delete_customer),

]