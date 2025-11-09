import os
import sys
import django

# Adicionar o diretório raiz ao path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'setup.settings')
django.setup()

from django.contrib.auth.models import User
from receitas_app.models import Category, Recipe, Ingredient, Instruction

# Limpar dados existentes
User.objects.all().delete()
Category.objects.all().delete()
Recipe.objects.all().delete()

# Criar usuário admin
User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
print("✓ Usuário admin criado")

# Criar categorias
categories = [
    {'name': 'Massas', 'description': 'Deliciosas receitas de massas italianas', 'icon': '🍝'},
    {'name': 'Sobremesas', 'description': 'Doces irresistíveis para adoçar seu dia', 'icon': '🍰'},
    {'name': 'Vegetarianos', 'description': 'Pratos saudáveis sem carne', 'icon': '🥗'},
    {'name': 'Carnes', 'description': 'Receitas variadas com carne', 'icon': '🥩'},
    {'name': 'Lanches', 'description': 'Opções rápidas e saborosas', 'icon': '🍔'},
]

category_objects = {}
for cat_data in categories:
    cat = Category.objects.create(**cat_data)
    category_objects[cat.name] = cat
print(f"✓ {len(categories)} categorias criadas")

# Criar receitas
recipes_data = [
    {
        'title': 'Espaguete a Carbonara',
        'category': category_objects['Massas'],
        'description': 'Receita clássica italiana com ovos, bacon e queijo',
        'image_url': '/placeholder.svg?height=400&width=400',
        'prep_time': 20,
        'ingredients': [
            {'name': 'Espaguete', 'quantity': '400 g', 'order': 1},
            {'name': 'Bacon', 'quantity': '200 g', 'order': 2},
            {'name': 'Ovos', 'quantity': '4 unidades', 'order': 3},
            {'name': 'Queijo Parmesão', 'quantity': '100 g', 'order': 4},
        ],
        'instructions': [
            {'step_number': 1, 'description': 'Cozinhe o espaguete em água salgada', 'order': 1},
            {'step_number': 2, 'description': 'Frite o bacon até ficar crocante', 'order': 2},
            {'step_number': 3, 'description': 'Misture os ovos com queijo', 'order': 3},
            {'step_number': 4, 'description': 'Combine tudo e sirva quente', 'order': 4},
        ]
    },
    {
        'title': 'Brownie de Chocolate',
        'category': category_objects['Sobremesas'],
        'description': 'Brownie delicioso e macio com chocolate belga',
        'image_url': '/placeholder.svg?height=400&width=400',
        'prep_time': 15,
        'ingredients': [
            {'name': 'Chocolate meio amargo', 'quantity': '200 g', 'order': 1},
            {'name': 'Manteiga', 'quantity': '100 g', 'order': 2},
            {'name': 'Ovos', 'quantity': '2 unidades', 'order': 3},
            {'name': 'Açúcar', 'quantity': '150 g', 'order': 4},
            {'name': 'Farinha', 'quantity': '50 g', 'order': 5},
        ],
        'instructions': [
            {'step_number': 1, 'description': 'Derreta chocolate e manteiga', 'order': 1},
            {'step_number': 2, 'description': 'Bata ovos com açúcar até ficar claro', 'order': 2},
            {'step_number': 3, 'description': 'Misture chocolate com ovos', 'order': 3},
            {'step_number': 4, 'description': 'Adicione farinha e mexa', 'order': 4},
            {'step_number': 5, 'description': 'Asse a 180 graus por 25 minutos', 'order': 5},
        ]
    },
]

# Criar receitas, ingredientes e instruções
for recipe_data in recipes_data:
    ingredients = recipe_data.pop('ingredients')
    instructions = recipe_data.pop('instructions')
    
    recipe = Recipe.objects.create(**recipe_data)
    
    for ing in ingredients:
        Ingredient.objects.create(recipe=recipe, **ing)
    
    for inst in instructions:
        Instruction.objects.create(recipe=recipe, **inst)

print(f"✓ {len(recipes_data)} receitas criadas com sucesso!")
print("\nDados iniciais carregados! Acesse com admin/admin123")
