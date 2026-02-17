from django.contrib import admin
from movies.models import Movies, Category
# Register your models here.


admin.site.register(Category)

@admin.register(Movies)
class MoviesAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "category", "created_at", "updated_at")
    list_filter = ("category", )

