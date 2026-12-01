from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskTrackerTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title="آزمایش Django",
            description="توضیح آزمایشی",
            due_date=date(2027, 1, 15),
        )

    def test_list_page(self):
        response = self.client.get(reverse("tasks:task_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "آزمایش Django")

    def test_detail_page_and_404(self):
        self.assertEqual(self.client.get(reverse("tasks:task_detail", args=[self.task.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("tasks:task_detail", args=[99999])).status_code, 404)

    def test_create_valid_and_invalid(self):
        response = self.client.post(reverse("tasks:task_create"), {
            "title": "فعالیت تازه", "description": "توضیح", "due_date": "2027-02-01"
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title="فعالیت تازه").exists())
        response = self.client.post(reverse("tasks:task_create"), {
            "title": "", "description": "", "due_date": "2027-02-01"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Task.objects.count(), 2)

    def test_edit(self):
        response = self.client.post(reverse("tasks:task_edit", args=[self.task.pk]), {
            "title": "عنوان ویرایش‌شده", "description": "جدید",
            "due_date": "2027-03-01", "is_completed": "on"
        })
        self.assertEqual(response.status_code, 302)
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "عنوان ویرایش‌شده")
        self.assertTrue(self.task.is_completed)

    def test_delete_requires_post(self):
        url = reverse("tasks:task_delete", args=[self.task.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Task.objects.filter(pk=self.task.pk).exists())
        self.client.post(url)
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_toggle_requires_post_and_changes_state(self):
        url = reverse("tasks:task_toggle", args=[self.task.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_completed)
