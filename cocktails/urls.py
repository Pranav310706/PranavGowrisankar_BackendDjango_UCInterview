from django.urls import path
from . import views

urlpatterns = [
    #path('',views.func,name="First")
    path('',views.cocktail_search,name='cocktail_search'),
    path('details/<str:cocktail_id>/',views.cocktail_details,name="cocktail_details"),
    #path('search_cocktail/',views.search_cocktail,name="search_cocktail")
]