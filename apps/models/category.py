from django.db.models import Model
from django.db.models.fields import CharField, SlugField
from django.utils.text import slugify


class Category(Model):
    name = CharField(max_length=255, unique=True)
    slug = SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name