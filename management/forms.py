from django import forms
from .models import Doctor

class Dr_Profile_Form(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = '__all__'
        widgets = {
            'dr_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
