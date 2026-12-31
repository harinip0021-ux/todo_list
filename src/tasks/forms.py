from django import forms
from .models import Task

class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            'title',
            'description',
            'assignee',
            'due_date',
            'priority',
            'status',
            'category',
        ]

        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
        
from django.contrib.auth.models import User


class ProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email']