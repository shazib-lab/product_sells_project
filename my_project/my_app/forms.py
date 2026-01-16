from django import forms
from .models import *

class ProductModelForm(forms.ModelForm):
    class Meta:
        model=ProductModel
        fields='__all__'
        exclude=['user']
        widgets = {
            'date': forms.DateInput(attrs={
                'class': 'date',
                'placeholder': 'YYYY-MM-DD',
                'type': 'date'
            })
        }
       

class studentForm(forms.ModelForm):
    class Meta:
        model=studentModel
        fields='__all__'