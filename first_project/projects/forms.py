from django import forms
from .models import Notebook, Collaboration, Rating

class NotebookForm(forms.ModelForm):
    class Meta:
        model = Notebook
        fields = ['file', 'description']

class CollaborationForm(forms.ModelForm):
    class Meta:
        model = Collaboration
        fields = ['role']

class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['stars', 'comment']