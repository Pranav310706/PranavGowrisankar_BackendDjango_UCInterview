from django.contrib import admin
from .models import SearchCount
# Register your models here.

#admin.site.register(SearchCount)
@admin.register(SearchCount)
class SearchCountAdmin(admin.ModelAdmin):
    list_display = ('drink_name','search_count')
    
