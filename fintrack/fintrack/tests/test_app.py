from django.contrib.auth.models import User
from django.test import TestCase
from apps.transactions.models import Transaction

class FlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("a", password="pass-word-123")
        self.client.force_login(self.user)

    def add(self, **extra):
        data = {"kind": "expense", "category": "Food", "amount": "250", "date": "2026-01-05", **extra}
        return self.client.post("/transactions/", data)

    def test_add_and_pages(self):
        self.assertEqual(self.add().status_code, 302)
        self.client.post("/budgets/", {"category": "Food", "limit": "100"})
        for url in ["/", "/transactions/", "/budgets/", "/api/summary/", "/export.csv"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_rejects_negative(self):
        self.add(amount="-5")
        self.assertEqual(Transaction.objects.count(), 0)

    def test_users_are_isolated(self):
        self.add()
        pk = Transaction.objects.get().pk
        self.client.force_login(User.objects.create_user("b"))
        self.assertEqual(self.client.post(f"/transactions/{pk}/delete/").status_code, 404)
        self.assertEqual(self.client.get(f"/transactions/{pk}/edit/").status_code, 404)
