
from django.db import models

"""
Database schema lives here
ORM classes go here
Tables are auto-generated
"""


class UserProfile(models.Model):

    """
    Business-level user profile
    (Not Django auth user yet)
    """

    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "user_profiles"