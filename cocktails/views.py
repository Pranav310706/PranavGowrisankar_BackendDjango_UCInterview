from django.shortcuts import render
from .forms import CocktailSearch
import requests
from .models import SearchCount
# Create your views here.

#def func(request):
    #return HttpResponse('Hello World')


def cocktail_search(request):
    form=CocktailSearch(request.GET or None)
    drinks=None
    query=None

    if form.is_valid():
        query=form.cleaned_data['query'].strip().lower()

        obj,created = SearchCount.objects.get_or_create(drink_name=query)
        obj.search_count += 1
        obj.save()

        url = f'https://www.thecocktaildb.com/api/json/v1/1/search.php?s={query}'
        response=requests.get(url)
        if response.status_code == 200:
            data = response.json()
            drinks=data.get('drinks')
    context={'form':form,'drinks':drinks,'query':query}
    return render(request,'cocktail_search.html',context)

def cocktail_details(request,cocktail_id):
    url = f'https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i={cocktail_id}'
    response=requests.get(url)
    drink=None
    ingredients=[]

    if response.status_code==200:
        data=response.json()
        if data.get('drinks'):
            drink=data['drinks'][0]  #Take whatever matches 1st with the id
        for i in range(1,4):
            ingredient=drink.get(f'strIngredient{i}') 
            measure=drink.get(f'strMeasure{i}')
            if ingredient:
                ingredients.append({
                    'ingredient':ingredient,
                    'measure':measure
                })
    context={'drink':drink,'ingredients':ingredients}
    return render(request,'cocktail_details.html',context)


"""def search_cocktail(request):
    query=request.GET.get('q','').strip().lower()
    if query:
        obj,created=SearchCount.objects.get_or_create(drink_name=query)
        # obj is the instance of class SearchCount 
        # If the item searched is there in the db then you store its search value if it is not there,then create and save its count
        obj.search_count+=1
        obj.save()"""