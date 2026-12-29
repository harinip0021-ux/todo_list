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
