from django.contrib import admin
from .models import ResearchPaper, Category

@admin.register(ResearchPaper)
class ResearchPaperAdmin(admin.ModelAdmin):
    # This shows the fields as columns in the Admin list
    list_display = ('title', 'author', 'category', 'status', 'is_favorite')
    
    # This allows you to toggle "Favorite" without clicking into the paper
    list_editable = ('status', 'is_favorite')
    
    # This adds a filter sidebar on the right
    list_filter = ('status', 'is_favorite', 'category')
    
    # This makes the search bar work for title and author
    search_fields = ('title', 'author')

admin.site.register(Category)