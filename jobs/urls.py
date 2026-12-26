from django.urls import path
from .  import views


urlpatterns = [
    path('', views.vacancy_list, name='home'),
    path('companies/', views.companies_list, name='companies'),
    path('create-vacancy/', views.create_vacancy, name='create_vacancy'),
    path('update-vacancy/<int:pk>', views.update_vacancy, name='update_vacancy'),
]
