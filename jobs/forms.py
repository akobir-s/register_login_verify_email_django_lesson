from django import forms
from .models import Vacancy, Company
from datetime import date

class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['title', 'company', 'job_type', 'salary', 'descrition' , 'deadline', 'is_remote',  ]
        



    def clean_salary(self):
        salary = self.cleaned_data['salary']
        if salary <= 0:
            raise forms.ValidationError('The salary must be more than 0')
        return salary

       
        
            


