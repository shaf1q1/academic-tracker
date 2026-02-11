from django.shortcuts import render
from .models import ResearchPaper, Category
from django.db.models import Q

def paperlist(request):
    # 1. Get filter parameters from the URL
    query = request.GET.get('q')
    cat_id = request.GET.get('category')
    
    # 2. Start with all papers
    papers = ResearchPaper.objects.all()
    categories = Category.objects.all() # We need this to show the tags on the page

    # 3. Apply Search Filter (if exists)
    if query:
        papers = papers.filter(
            Q(title__icontains=query) | 
            Q(author__icontains=query) |
            Q(abstract__icontains=query)
        )
    
    # 4. Apply Category Filter (if exists)
    if cat_id:
        papers = papers.filter(category_id=cat_id)
        
    # 5. Send everything to the template
    context = {
        'papers': papers, 
        'categories': categories, 
        'query': query,
        'active_category': cat_id,
        'stats': {
            'total': ResearchPaper.objects.count(),
            'to_read': ResearchPaper.objects.filter(status='TO_READ').count(),
            'reading': ResearchPaper.objects.filter(status='READING').count(),
            'completed': ResearchPaper.objects.filter(status='COMPLETED').count(),
        }
    }
    return render(request, 'tracker/paperlist.html', context)