from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from .models import Vacancy, Company
from  django.db import connection, reset_queries
from .forms import VacancyForm
from django.http import HttpResponse
from django.core.exceptions import PermissionDenied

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


