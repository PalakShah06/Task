from django import forms

class SearchForm(forms.Form):
    query = forms.CharField(label='Search for a cocktail', max_length=100)
