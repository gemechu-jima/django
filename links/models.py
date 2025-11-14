from django.db import models
from django.utils.text import slugify

# Create your models here.

class Link(models.Model):
    name = models.CharField(max_length=200)
    url = models.URLField()
    slug=models.SlugField(unique=True, blank=True)
    clicks=models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.name} -- {self.url}"
    
    def increment_clicks(self):
        self.clicks + 1
        self.save()
        
        
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Link.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    
