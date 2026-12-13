from django.db import models


class Topic(models.Model):
    """Тема справочника, объединяющая связанные термины."""

    name = models.CharField("название", max_length=80)

    class Meta:
        verbose_name = "тема"
        verbose_name_plural = "темы"

    def __str__(self):
        return self.name


class Term(models.Model):
    """Термин с определением, принадлежащий одной теме."""

    term = models.CharField("термин", max_length=100)
    definition = models.TextField("определение")
    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name="terms",
        verbose_name="тема",
    )

    class Meta:
        verbose_name = "термин"
        verbose_name_plural = "термины"

    def __str__(self):
        return self.term
