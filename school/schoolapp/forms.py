from django import forms
from . models import Student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['firstname','lastname','age','course']
        widgets={
            'firstname':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter a name'}),
            'lastname':forms.TextInput(attrs={'class':'form-control'}),
            'age':forms.NumberInput(attrs={'class':'form-control'}),
            'course':forms.Select(choices=[
                                ('MIT','MIT'),
                                ('Cybersecurity','Cybersecurity'),
                                ('Data Science','Data Science'),
                                ('Artificial Intelligence','Artificial Intelligence'),
                            ],attrs={'class':'form-control'}
                            )
        }

class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password','password1']      #'__all__'-shows all fields