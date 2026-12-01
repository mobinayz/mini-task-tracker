from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان فعالیت")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ثبت")
    due_date = models.DateField(verbose_name="تاریخ موعد")
    is_completed = models.BooleanField(default=False, verbose_name="انجام شده")

    class Meta:
        ordering = ["is_completed", "due_date", "-created_at"]
        verbose_name = "فعالیت"
        verbose_name_plural = "فعالیت‌ها"

    def __str__(self):
        return self.title
