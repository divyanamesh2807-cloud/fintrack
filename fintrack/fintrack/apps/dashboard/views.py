from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from apps.transactions.models import Budget, Transaction

def month_data(user):
    today = timezone.localdate()
    rows = Transaction.objects.filter(user=user, date__year=today.year, date__month=today.month)
    totals = {r["kind"]: r["s"] for r in rows.values("kind").order_by("kind").annotate(s=Sum("amount"))}
    spent = {r["category"]: r["s"] for r in rows.filter(kind="expense").values("category").order_by("category").annotate(s=Sum("amount"))}
    income, expense = totals.get("income", 0), totals.get("expense", 0)
    budgets = [{"category": b.category, "limit": b.limit, "spent": spent.get(b.category, 0), "over": spent.get(b.category, 0) > b.limit}
               for b in Budget.objects.filter(user=user)]
    trend = []
    for back in range(5, -1, -1):
        y, m = divmod(today.year * 12 + today.month - 1 - back, 12)
        q = Transaction.objects.filter(user=user, date__year=y, date__month=m + 1)
        trend.append({"month": f"{y}-{m + 1:02}", **{k: float(q.filter(kind=k).aggregate(s=Sum("amount"))["s"] or 0) for k in ("income", "expense")}})
    return {"income": income, "expense": expense, "balance": income - expense, "budgets": budgets,
            "categories": {k: float(v) for k, v in spent.items()}, "trend": trend}

@login_required
def dashboard(request):
    return render(request, "dashboard.html", month_data(request.user))

@login_required
def summary(request):
    return JsonResponse(month_data(request.user))

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "title": "Create your account"})
