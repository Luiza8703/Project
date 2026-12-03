from django import forms
from .models import Article

class ArrticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content']