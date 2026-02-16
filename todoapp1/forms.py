from django import forms

from django.forms import ModelForm

from todoapp1.models import Todo


class TodoForm(ModelForm):
    class Meta:
        model=Todo
        fields='__all__'
        widgets={'message':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your message'})}