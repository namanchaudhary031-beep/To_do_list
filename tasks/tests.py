from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskTests(TestCase):
    def setUp(self):
        self.pending = Task.objects.create(title="Pending one", description="d")
        self.done = Task.objects.create(title="Done one", completed=True)

    def test_empty_state(self):
        Task.objects.all().delete()
        r = self.client.get(reverse("task_list"))
        self.assertContains(r, "No tasks yet")

    def test_list_shows_tasks(self):
        r = self.client.get(reverse("task_list"))
        self.assertContains(r, "My To-Do List")
        self.assertContains(r, "Pending one")
        self.assertContains(r, "Done one")

    def test_create(self):
        r = self.client.post(reverse("task_create"), {"title": "New", "description": "x"})
        self.assertRedirects(r, reverse("task_list"))
        self.assertTrue(Task.objects.filter(title="New").exists())

    def test_create_blank_title_rejected(self):
        r = self.client.post(reverse("task_create"), {"title": "   ", "description": ""})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Task.objects.count(), 2)

    def test_update(self):
        self.client.post(reverse("task_update", args=[self.pending.pk]), {"title": "Edited", "description": "y"})
        self.pending.refresh_from_db()
        self.assertEqual(self.pending.title, "Edited")

    def test_toggle(self):
        self.client.post(reverse("task_toggle", args=[self.pending.pk]))
        self.pending.refresh_from_db()
        self.assertTrue(self.pending.completed)
        self.client.post(reverse("task_toggle", args=[self.pending.pk]))
        self.pending.refresh_from_db()
        self.assertFalse(self.pending.completed)

    def test_toggle_get_not_allowed(self):
        self.assertEqual(self.client.get(reverse("task_toggle", args=[self.pending.pk])).status_code, 405)

    def test_delete(self):
        self.client.post(reverse("task_delete", args=[self.pending.pk]))
        self.assertFalse(Task.objects.filter(pk=self.pending.pk).exists())

    def test_csrf_enforced(self):
        from django.test import Client
        c = Client(enforce_csrf_checks=True)
        self.assertEqual(c.post(reverse("task_create"), {"title": "x"}).status_code, 403)
