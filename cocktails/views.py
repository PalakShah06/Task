from django.shortcuts import HttpResponse
from django.http import JsonResponse
from .utils import api
from .forms import SearchForm
from .models import Cocktail
from django.shortcuts import render
import requests
# Create your views here.
def search_cocktails(request):
    form = SearchForm(request.GET or None)
    results = []
    query = ''

    if form.is_valid():
        query = form.cleaned_data['query']
        
        # Search in local DB
        db_results = list(Cocktail.objects.filter(name__icontains=query))
        results.extend(db_results)

        # If nothing found in DB, search via API
        if not db_results:
            url = f'https://www.thecocktaildb.com/api/json/v1/1/search.php?s={query}'
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                if data.get('drinks'):
                    for drink in data['drinks']:
                        cocktail = {
                            'name': drink['strDrink'],
                            'ingredients': ", ".join([
                                drink.get(f"strIngredient{i}")
                                for i in range(1, 16)
                                if drink.get(f"strIngredient{i}")
                            ]),
                            'instructions': drink['strInstructions'],
                            'image': drink['strDrinkThumb']
                        }
                        results.append(cocktail)

    return render(request, 'cocktails/search.html', {
        'form': form,
        'results': results,
        'query': query
    })


def home(request):
    return HttpResponse("Welcome to my Bar!!")

def api_view(request):
    data = api()
    return JsonResponse(data)