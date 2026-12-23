from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Food
from .forms import FoodForm



def food_list(request):

    foods = Food.objects.all()

    name = request.GET.get('name')
    category = request.GET.get('category')

    if name:
        foods = foods.filter(name__icontains=name)

    if category:
        foods = foods.filter(category=category)

    return render(request, 'foods/food_list.html', {
        'foods': foods,
        'name': name or '',
        'category': category or '',
    })



def food_create(request):

    if request.method == 'POST':

        form = FoodForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, 'Food added successfully!')

            return redirect('food_list')

    else:
        form = FoodForm()

    return render(request, 'foods/food_form.html', {'form': form})



def food_detail(request, pk):

    food = get_object_or_404(Food, pk=pk)

    return render(request, 'foods/food_detail.html', {
        'food': food
    })


def food_update(request, pk):

    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':

        form = FoodForm(request.POST, instance=food)

        if form.is_valid():
            form.save()

            messages.success(request, 'Food updated successfully!')

            return redirect('food_list')

    else:
        form = FoodForm(instance=food)

    return render(request, 'foods/food_form.html', {'form': form})



def food_delete(request, pk):

    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':

        food.delete()

        messages.success(request, 'Food deleted successfully!')

        return redirect('food_list')

    return render(request, 'foods/food_confirm_delete.html', {
        'food': food
    })