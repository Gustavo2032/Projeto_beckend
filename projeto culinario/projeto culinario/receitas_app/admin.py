from django.contrib import admin
from .models import Category, Recipe, Ingredient, Instruction

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'prep_time', 'created_at']
    search_fields = ['title', 'category__name']
    list_filter = ['category', 'created_at']

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ['name', 'quantity', 'recipe']
    search_fields = ['name', 'recipe__title']

@admin.register(Instruction)
class InstructionAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'step_number']
    search_fields = ['recipe__title']
    list_filter = ['recipe']
