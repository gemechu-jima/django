from django import forms
from .models import Link


class LinkForm(forms.ModelForm):
    class Meta:
        model = Link
        fields = ["name", "url", "slug"]
        widgets = {
            "name": forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-md px-4 py-2'
            }),
            "url": forms.URLInput(attrs={
                'class': 'w-full border border-gray-300 rounded-md px-4 py-2'
            }),
            "slug": forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-md px-4 py-2'
            }),
        }