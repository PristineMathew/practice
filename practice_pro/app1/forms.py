from django import forms
from app1.models import Employee

class EmployeeModelForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields=['name','place','designation','age']
        widgets= {
            "name":forms.TextInput(attrs={'class':'form-control','placeholder':'name'}),
            "place":forms.TextInput(attrs={'class':'form-control','placeholder':'place'}),
            "designation":forms.TextInput(attrs={'class':'form-control','placeholder':'designation'}),
            "age":forms.NumberInput(attrs={'class':'form-control','placeholder':'age'})
        }

