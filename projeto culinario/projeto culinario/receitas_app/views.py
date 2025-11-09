from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.forms import modelformset_factory
from .models import Category, Recipe, Ingredient, Instruction
from .forms import LoginForm, RecipeForm, IngredientForm, InstructionForm

def index(request):
    categories = Category.objects.all()[:6]
    return render(request, 'index.html', {'categories': categories})

def categorias(request):
    categories = Category.objects.all()
    return render(request, 'categorias.html', {'categories': categories})

def categoria_detalhes(request, categoria_id):
    category = get_object_or_404(Category, id=categoria_id)
    recipes = category.recipes.all()
    return render(request, 'categoria_detalhes.html', {
        'category': category,
        'recipes': recipes
    })

def buscar(request):
    query = request.GET.get('q', '')
    recipes = Recipe.objects.all()
    
    if query:
        recipes = recipes.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(ingredients__name__icontains=query)
        ).distinct()
    
    return render(request, 'buscar.html', {
        'recipes': recipes,
        'query': query
    })

def receita_detalhes(request, receita_id):
    recipe = get_object_or_404(Recipe, id=receita_id)
    ingredients = recipe.ingredients.all().order_by('order')
    instructions = recipe.instructions.all().order_by('order')
    
    return render(request, 'receita_detalhes.html', {
        'recipe': recipe,
        'ingredients': ingredients,
        'instructions': instructions
    })

def is_admin(user):
    return user.is_staff or user.is_superuser

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user and is_admin(user):
                login(request, user)
                return redirect('admin_dashboard')
            else:
                form.add_error(None, 'Credenciais inválidas ou usuário sem permissões de admin')
    else:
        form = LoginForm()
    
    return render(request, 'admin/login.html', {'form': form})

def admin_logout(request):
    logout(request)
    return redirect('index')

@login_required(login_url='admin_login')
@user_passes_test(is_admin)
def admin_dashboard(request):
    recipes = Recipe.objects.all()
    return render(request, 'admin/dashboard.html', {'recipes': recipes})

@login_required(login_url='admin_login')
@user_passes_test(is_admin)
def admin_nova_receita(request):
    IngredientFormSet = modelformset_factory(Ingredient, form=IngredientForm, extra=3)
    InstructionFormSet = modelformset_factory(Instruction, form=InstructionForm, extra=3)
    
    if request.method == 'POST':
        recipe_form = RecipeForm(request.POST)
        ingredient_formset = IngredientFormSet(request.POST, prefix='ingredients')
        instruction_formset = InstructionFormSet(request.POST, prefix='instructions')
        
        if recipe_form.is_valid() and ingredient_formset.is_valid() and instruction_formset.is_valid():
            recipe = recipe_form.save()
            
            for form in ingredient_formset:
                if form.cleaned_data:
                    ingredient = form.save(commit=False)
                    ingredient.recipe = recipe
                    ingredient.save()
            
            for form in instruction_formset:
                if form.cleaned_data:
                    instruction = form.save(commit=False)
                    instruction.recipe = recipe
                    instruction.save()
            
            return redirect('admin_dashboard')
    else:
        recipe_form = RecipeForm()
        ingredient_formset = IngredientFormSet(queryset=Ingredient.objects.none(), prefix='ingredients')
        instruction_formset = InstructionFormSet(queryset=Instruction.objects.none(), prefix='instructions')
    
    return render(request, 'admin/form.html', {
        'recipe_form': recipe_form,
        'ingredient_formset': ingredient_formset,
        'instruction_formset': instruction_formset,
        'titulo': 'Nova Receita'
    })

@login_required(login_url='admin_login')
@user_passes_test(is_admin)
def admin_editar_receita(request, receita_id):
    recipe = get_object_or_404(Recipe, id=receita_id)
    IngredientFormSet = modelformset_factory(Ingredient, form=IngredientForm, extra=1)
    InstructionFormSet = modelformset_factory(Instruction, form=InstructionForm, extra=1)
    
    if request.method == 'POST':
        recipe_form = RecipeForm(request.POST, instance=recipe)
        ingredient_formset = IngredientFormSet(request.POST, prefix='ingredients', queryset=recipe.ingredients.all())
        instruction_formset = InstructionFormSet(request.POST, prefix='instructions', queryset=recipe.instructions.all())
        
        if recipe_form.is_valid() and ingredient_formset.is_valid() and instruction_formset.is_valid():
            recipe = recipe_form.save()
            
            for form in ingredient_formset:
                if form.cleaned_data:
                    ingredient = form.save(commit=False)
                    ingredient.recipe = recipe
                    ingredient.save()
            
            for form in instruction_formset:
                if form.cleaned_data:
                    instruction = form.save(commit=False)
                    instruction.recipe = recipe
                    instruction.save()
            
            return redirect('admin_dashboard')
    else:
        recipe_form = RecipeForm(instance=recipe)
        ingredient_formset = IngredientFormSet(prefix='ingredients', queryset=recipe.ingredients.all())
        instruction_formset = InstructionFormSet(prefix='instructions', queryset=recipe.instructions.all())
    
    return render(request, 'admin/form.html', {
        'recipe_form': recipe_form,
        'ingredient_formset': ingredient_formset,
        'instruction_formset': instruction_formset,
        'titulo': f'Editar {recipe.title}'
    })

@login_required(login_url='admin_login')
@user_passes_test(is_admin)
def admin_deletar_receita(request, receita_id):
    recipe = get_object_or_404(Recipe, id=receita_id)
    
    if request.method == 'POST':
        recipe.delete()
        return redirect('admin_dashboard')
    
    return render(request, 'admin/confirm_delete.html', {'recipe': recipe})
