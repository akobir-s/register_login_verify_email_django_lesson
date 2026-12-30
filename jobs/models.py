from django.db import models
from django.conf import settings
from django.utils.text import slugify
import secrets


class Company(models.Model):

    name = models.CharField(max_length=255, unique=True)
    city = models.CharField(max_length=200)
    website = models.URLField(blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    slug = models.CharField(null=True)

    class Meta:
        verbose_name_plural = 'Companies'

    def __str__(self):
        return f'{self.name}'

    def delete(self, *args, **kwargs):
        self.is_deleted = True
        self.save()

    def save(self, *args, **kwargs):

        if self.pk is None:
            self.slug = slugify(self.name + '-' + secrets.token_hex(3))

        return super().save(*args, **kwargs)


    def hard_delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)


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


class ActivityLog(models.Model):

    company_name = models.CharField(max_length=255)
    action = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.company_name}, {self.action}'