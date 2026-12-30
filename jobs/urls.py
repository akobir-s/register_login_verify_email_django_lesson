from django.urls import path
from .  import views


urlpatterns = [
    path('', views.vacancy_list, name='home'),
    path('companies/', views.companies_list, name='companies'),
    path('create-vacancy/', views.create_vacancy, name='create_vacancy'),
    path('update-vacancy/<int:pk>', views.update_vacancy, name='update_vacancy'),
    path('company-list', views.ComapanyListView.as_view(), name='company-list'),
    path('company-create', views.CompanyCreateView.as_view(), name='company-create'),
    path('company-update/<slug:slug>', views.CompanyUpdateView.as_view(), name='company-update'),
    path('company-delete/<slug:slug>', views.CompanyDeleteView.as_view(), name='company-delete'),
    path('company-hard-delete/<slug:slug>', views.delete_company, name='company-hard-delete'),
    path('company-detail/<slug:slug>', views.CompanyDetailView.as_view(), name='company-detail'),
]
