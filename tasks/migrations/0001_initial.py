# Generated for the Mini Task Tracker project.
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Task",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200, verbose_name="عنوان فعالیت")),
                ("description", models.TextField(blank=True, verbose_name="توضیحات")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="زمان ثبت")),
                ("due_date", models.DateField(verbose_name="تاریخ موعد")),
                ("is_completed", models.BooleanField(default=False, verbose_name="انجام شده")),
            ],
            options={
                "verbose_name": "فعالیت",
                "verbose_name_plural": "فعالیت‌ها",
                "ordering": ["is_completed", "due_date", "-created_at"],
            },
        ),
    ]
