from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from .models import Vacancy, Company
from  django.db import connection, reset_queries
from .forms import VacancyForm
from django.core.exceptions import PermissionDenied
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

def is_owner(user, vacancy):
    return user == vacancy.created_by


@login_required
def vacancy_list(request):
    vacancies = Vacancy.objects.select_related('company', 'created_by').order_by('-created_at')

    return  render(request, 'jobs/list.html', {'vacancies': vacancies})






@login_required
def companies_list(request):
    reset_queries()
    companies = Company.objects.prefetch_related('vacancies')

    response = render(request, 'jobs/companies.html', {'companies': companies})

    print(len(connection.queries))

    return response



@login_required
@permission_required('jobs.add_vacancy', raise_exception=True)
def create_vacancy(request):
    form = VacancyForm()
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            vacancy = form.save(commit=False)
            vacancy.created_by = request.user
            vacancy.save()
            return redirect('home')

    return render(request, 'jobs/form.html', {'form': form})



@login_required
def update_vacancy(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)
    if not is_owner(request.user, vacancy):
        raise PermissionDenied
    form = VacancyForm(instance=vacancy)
    if request.method == 'POST':
        form = VacancyForm(request.POST, instance=vacancy)
        if form.is_valid():
            vacancy = form.save(commit=False)
            vacancy.save()
            return redirect('home')

    return render(request, 'jobs/form.html', {'form': form, 'vacancy': vacancy})


class ComapanyListView(ListView):
    model = Company
    def get_queryset(self):
        return Company.objects.prefetch_related('vacancies').filter(is_deleted=False)


class CompanyCreateView(CreateView):
    model  = Company
    fields = ['name', 'city', 'website']

    success_url = reverse_lazy('company-list')


class CompanyDetailView(DetailView):
    model = Company

class CompanyUpdateView(LoginRequiredMixin, UpdateView):
    model = Company
    fields = ['name', 'city', 'website']
    success_url = reverse_lazy('company-list')



class CompanyDeleteView(UserPassesTestMixin, DeleteView):
    model = Company
    success_url = reverse_lazy('company-list')

    def test_func(self):
        return self.request.user.is_superuser


def delete_company(request, slug):
    company = get_object_or_404(Company, slug=slug)

    if request.method=='POST':
        company.hard_delete()
        return redirect('company-list')

    return render(request, 'jobs/company_confirm_delete.html')