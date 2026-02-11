from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class ResearchPaper(models.Model):
    # Defining the status options
    STATUS_CHOICES = [
        ('TO_READ', 'To Read'),
        ('READING', 'Currently Reading'),
        ('COMPLETED', 'Completed'),
    ]

    # Core Fields
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    published_date = models.DateField()
    abstract = models.TextField()
    
    # Relationship & Organization
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TO_READ')
    is_favorite = models.BooleanField(default=False)
    
    # File Upload (Optional: requires 'Pillow' library for some file types, 
    # but for PDFs, standard FileField works)
    pdf_file = models.FileField(upload_to='research_pdfs/', null=True, blank=True)

    def __str__(self):
        return self.title