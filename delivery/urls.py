# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.show_delivery),
#     path('show/', views.show_delivery),
#     path('add/', views.add_delivery),
#     path('edit/<int:id>/', views.edit_delivery),
#     path('delete/<int:id>/', views.delete_delivery),
#     path('register/', views.register),
# ]

from django.urls import path
from .views import *
from . import views

urlpatterns = [

    path('', ShowDeliveryView.as_view()),

    path('show/', ShowDeliveryView.as_view()),

    path('add/', AddDeliveryView.as_view()),

    path('edit/<int:id>/', EditDeliveryView.as_view()),

    path('delete/<int:id>/', DeleteDeliveryView.as_view()),

    path('register/', RegisterView.as_view()),

    path('api/delivery/', views.DeliveryListCreateAPI.as_view()),

]