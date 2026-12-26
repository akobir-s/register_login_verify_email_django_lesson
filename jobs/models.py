from django.db import models
from django.conf import settings


class Company(models.Model):

    name = models.CharField(max_length=255, unique=True)
    city = models.CharField(max_length=200)
    website = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Companies'

    def __str__(self):
        return f'{self.name}'


class Vacancy(models.Model):
    JOBS_TYPE = (
        ('full', 'Full-Time'),
        ('part', 'Part-Time'),
        ('intern', 'Internship'),
    )
    title = models.CharField(max_length=200)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='vacancies')
    descrition = models.TextField(blank=True, null=True)
    salary = models.IntegerField()
    is_remote = models.BooleanField(default=False)
    job_type = models.CharField(max_length=15, choices=JOBS_TYPE, default='full')
    deadline = models.DateField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='vacancies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Vacancies'

    def __str__(self):
        return f'{self.title}, {self.company.name}'