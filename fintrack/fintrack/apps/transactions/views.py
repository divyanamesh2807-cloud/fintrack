import csv
from django import forms
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Budget, Transaction

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["kind", "category", "amount", "date", "note"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ["category", "limit"]

@login_required
def transactions(request, pk=None):
    mine = Transaction.objects.filter(user=request.user)
    item = get_object_or_404(mine, pk=pk) if pk else Transaction(user=request.user)
    form = TransactionForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("transactions")
    return render(request, "transactions.html", {"form": form, "rows": mine, "editing": pk})

@login_required
@require_POST
def delete(request, pk):
    get_object_or_404(Transaction, pk=pk, user=request.user).delete()
    return redirect("transactions")

@login_required
def budgets(request):
    form = BudgetForm(request.POST or None)
    if form.is_valid():
        Budget.objects.update_or_create(user=request.user, category=form.cleaned_data["category"],
                                        defaults={"limit": form.cleaned_data["limit"]})
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "title": "Set a monthly budget"})

def safe(text):  # stop spreadsheet formula injection
    return "'" + text if text.startswith(("=", "+", "-", "@")) else text

@login_required
def export(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="transactions.csv"'
    out = csv.writer(response)
    out.writerow(["date", "type", "category", "amount", "note"])
    for t in Transaction.objects.filter(user=request.user):
        out.writerow([t.date, t.kind, t.category, t.amount, safe(t.note)])
    return response
