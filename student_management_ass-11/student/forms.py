from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Student Name'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email Address'
            }),
            'age': forms.NumberInput(attrs={
                'placeholder': 'Age'
            }),
            'department': forms.TextInput(attrs={
                'placeholder': 'Department'
            }),
        }