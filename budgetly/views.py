from django.shortcuts import render
from budgetly.models import Income


def dashboard_view(request):
    total_income = sum(income.amount for income in Income.objects.all())
    total_expenses = sum(expense.amount for expense in Expense.objects.all())
    balance = total_income - total_expenses

    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'balance': balance
    }
    return render(request, 'dashboard/dashboard.html', context)
