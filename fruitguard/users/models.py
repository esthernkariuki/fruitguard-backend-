from django.db import models

class Users(models.Model):
    ROLE_CHOICES = [
        ('farmer', 'Farmer'),
        ('agrovet', 'Agrovet'),
        ('admin', 'Admin'),
    ]

    user_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=50)
    email = models.EmailField(max_length=50, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    user_type = models.CharField(max_length=50, choices=ROLE_CHOICES, default='farmer')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.user_type})"
