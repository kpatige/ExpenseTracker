from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import datetime, timedelta
from django.http import JsonResponse
import json
from .models import Category, Expense
from .forms import CategoryForm, ExpenseForm


@login_required
def dashboard(request):
    """Dashboard view with monthly totals, category breakdown, and charts"""
    today = timezone.now().date()
    current_month = today.month
    current_year = today.year
    
    # Get current month expenses for the logged-in user
    monthly_expenses = Expense.objects.filter(
        user=request.user,
        date__month=current_month,
        date__year=current_year
    )
    
    # Calculate total expenses for current month
    monthly_total = monthly_expenses.aggregate(total=Sum('amount'))['total']
    if monthly_total is None:
        monthly_total = 0
    else:
        monthly_total = float(monthly_total)
    
    # Category-wise expenses using values + annotate
    category_totals = monthly_expenses.values('category__name').annotate(
        total=Sum('amount'),
        count=Count('id')
    ).order_by('-total')
    
    # Recent expenses (last 10)
    recent_expenses = Expense.objects.filter(user=request.user).order_by('-date', '-created_at')[:10]
    
    # Get all categories for the user
    categories = Category.objects.filter(user=request.user).order_by('name')
    
    # Prepare data for Chart.js
    category_labels = [item['category__name'] for item in category_totals] if category_totals else []
    category_amounts = [float(item['total'] or 0) for item in category_totals] if category_totals else []
    
    # Monthly expenses for last 6 months (for bar chart)
    monthly_data = []
    for i in range(5, -1, -1):  # Last 6 months
        month_date = today - timedelta(days=30 * i)
        month_total = Expense.objects.filter(
            user=request.user,
            date__month=month_date.month,
            date__year=month_date.year
        ).aggregate(total=Sum('amount'))['total'] or 0
        monthly_data.append({
            'month': month_date.strftime('%b %Y'),
            'total': float(month_total)
        })
    
    context = {
        'monthly_total': monthly_total,
        'category_totals': category_totals,
        'recent_expenses': recent_expenses,
        'categories': categories,
        'category_labels': json.dumps(category_labels),
        'category_amounts': json.dumps(category_amounts),
        'monthly_data': json.dumps(monthly_data),
        'current_month': today.strftime('%B %Y'),
    }
    
    return render(request, 'expenses/dashboard.html', context)


@login_required
def add_expense(request):
    """View to add a new expense"""
    if request.method == 'POST':
        form = ExpenseForm(request.POST, user=request.user)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('dashboard')
    else:
        form = ExpenseForm(user=request.user)
    
    return render(request, 'expenses/add_expense.html', {'form': form})


@login_required
def add_category(request):
    """View to add a new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST, user=request.user)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('add_category')
    else:
        form = CategoryForm(user=request.user)
    
    # Get user's existing categories
    categories = Category.objects.filter(user=request.user).order_by('name')
    
    return render(request, 'expenses/add_category.html', {
        'form': form,
        'categories': categories
    })


@login_required
def list_expenses(request):
    """View to list all expenses with filtering"""
    expenses = Expense.objects.filter(user=request.user).order_by('-date', '-created_at')
    
    # Filter by category if provided
    category_id = request.GET.get('category')
    if category_id:
        expenses = expenses.filter(category_id=category_id)
    
    # Filter by month and/or year if provided
    month = request.GET.get('month')
    year = request.GET.get('year')
    if month:
        try:
            expenses = expenses.filter(date__month=int(month))
        except (ValueError, TypeError):
            pass
    if year:
        try:
            expenses = expenses.filter(date__year=int(year))
        except (ValueError, TypeError):
            pass
    
    # Get total for filtered expenses
    total = expenses.aggregate(total=Sum('amount'))['total'] or 0
    
    # Get all categories for filter dropdown
    categories = Category.objects.filter(user=request.user).order_by('name')
    
    context = {
        'expenses': expenses,
        'categories': categories,
        'total': total,
        'selected_category': int(category_id) if category_id else None,
        'selected_month': month,
        'selected_year': year,
    }
    
    return render(request, 'expenses/list_expenses.html', context)


@login_required
def delete_expense(request, expense_id):
    """View to delete an expense"""
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('list_expenses')
    
    return render(request, 'expenses/delete_expense.html', {'expense': expense})

