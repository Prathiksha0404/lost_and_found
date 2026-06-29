from django import forms
from .models import ItemPost

class ItemPostForm(forms.ModelForm):
    class Meta:
        model = ItemPost
        fields = ['title', 'description', 'category', 'post_type', 'location', 'contact_info']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Item Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'post_type': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Where did you find/lose it?'}),
            'contact_info': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone or Email'}),
        }
