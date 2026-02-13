from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image_before = models.ImageField(upload_to='projects/before/')
    image_after = models.ImageField(upload_to='projects/after/')
    date_created = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False, verbose_name="À la Une (Accueil)")

    def __str__(self):
        return self.title

    def __str__(self):
        return self.title
    
    
class Contact(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nom")
    email = models.EmailField(verbose_name="Email")
    message = models.TextField(verbose_name="Message")
    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message de {self.name}"