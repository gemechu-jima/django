from django import forms


class LinkForm(forms.Form):
    name=forms.CharField(max_length=100, label='Link Name')
    url=forms.URLField(label='Link URL')
    slug=forms.SlugField(required=False, label='Link Slug')