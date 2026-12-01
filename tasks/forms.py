from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date", "is_completed"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "مثلاً: مطالعه فصل اول"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "جزئیات فعالیت..."}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
            "is_completed": forms.CheckboxInput(),
        }
        labels = {
            "title": "عنوان فعالیت",
            "description": "توضیحات",
            "due_date": "تاریخ موعد انجام",
            "is_completed": "این فعالیت انجام شده است",
        }

    def clean_title(self):
        title = self.cleaned_data.get("title", "").strip()
        if not title:
            raise forms.ValidationError("وارد کردن عنوان الزامی است.")
        if len(title) > 200:
            raise forms.ValidationError("عنوان نباید بیشتر از ۲۰۰ کاراکتر باشد.")
        return title
