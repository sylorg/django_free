from django.db import models

class GuestbookEntry(models.Model):
    full_name = models.CharField("ФИО", max_length=200)
    email = models.EmailField("Email")
    text = models.TextField("Текст отзыва")
    approved = models.BooleanField("Проверено", default=False)

    class Meta:
        verbose_name = "запись в книге отзывов"
        verbose_name_plural = "записи в книге отзывов"
        ordering = ["-pk"]

    def __str__(self):
        return self.full_name
