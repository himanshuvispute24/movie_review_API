from django.contrib import admin

from .models import Movie, home  # Impo rt your model(s)

# Register your models here.
admin.site.register(Movie)  # Register the Movie model
admin.site.site_header = "Movie Review Admin"  # Custom admin site 
admin.site.site_title = "Movie Review Admin Portal"  # Custom admin site title
admin.site.index_title = "Welcome to Movie Review Admin"  # Custom admin index title
admin.site.site_url = "https://www.example.com"  # Custom admin site URL (optional)
admin.site.site_logo = "https://www.example.com/logo.png"  # Custom admin site logo (optional)
admin.site.site_description = "Admin portal for managing movie reviews"  # Custom admin site description (optional)
admin.site.enable_nav_sidebar = False  # Disable the sidebar (optional)
admin.site.empty_value_display = 'N/A'  # Custom display for empty values (optional)
admin.site.default_permissions = ('add', 'change', 'delete', 'view')  # Default permissions for the admin site (optional)
admin.site.register(home)  
