from django import forms

class CocktailSearch(forms.Form):
    query = forms.CharField(
        label="Search by name",
        max_length=50)