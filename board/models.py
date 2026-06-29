from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class ItemPost(models.Model):
    TYPE_CHOICES = (
        ('Lost', 'Lost'),
        ('Found', 'Found'),
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    post_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    location = models.CharField(max_length=255)
    contact_info = models.CharField(max_length=255)
    date_posted = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"[{self.post_type}] {self.title}"
