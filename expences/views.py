from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from .models import Expense, Category

# Create your views here.

def expense_list(request):
    expenses = Expense.objects.all().order_by('-date')
    total = expenses.aggregate(total=Sum('amount'))['total'] or 0

    return render(request, 'expense/list.html', {'expenses': expenses, 'total': total})


def create_expense(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        Expense.objects.create(
            category_id=request.POST.get('category_id'),
            name=request.POST.get('name'),
            amount=request.POST.get('amount'),
            date=request.POST.get('date'),
            comment=request.POST.get('comment'),
        )
        return redirect('expense_list')

    return render(request, 'expense/create.html', {'categories': categories})


def update_expense(request, pk):
    categories = Category.objects.all()
    expense = get_object_or_404(Expense, pk=pk)

    if request.method == 'POST':
        expense.category_id = request.POST.get('category_id')
        expense.name = request.POST.get('name')
        expense.amount = request.POST.get('amount')
        expense.date = request.POST.get('date')
        expense.comment = request.POST.get('comment')

        expense.save()

        return redirect('expense_list')

    return render(request, 'expense/update.html', {'categories': categories, 'expense': expense})


def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)

    if request.method == 'POST':
        expense.delete()

        return redirect('expense_list')

    return render(request, 'expense/delete.html', {'expense': expense})


def category_list(request):
    categories = Category.objects.all()

    return render(request, 'expense_category/list.html', {'categories': categories})


def create_category(request):
    if request.method == 'POST':
        Category.objects.create(
            name=request.POST.get('name'),
        )
        return redirect('expense_category_list')

    return render(request, 'expense_category/create.html')


def update_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.name = request.POST.get('name')
        category.save()

        return redirect('expense_category_list')

    return render(request, 'expense_category/update.html', {'category': category})


def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.delete()

        return redirect('expense_category_list')

    return render(request, 'expense_category/delete.html', {'category': category})
