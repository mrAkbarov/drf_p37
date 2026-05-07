from django.contrib.auth.models import User
from django.db.models import Model, ForeignKey, CASCADE, ManyToManyField
from django.db.models.fields import CharField, TextField, PositiveIntegerField, DateTimeField

from apps.models import Category, Tag


class Post(Model):
    author = ForeignKey(
        User,
        on_delete=CASCADE,
        related_name='posts'
    )

    category = ForeignKey(
        Category,
        on_delete=CASCADE,
        related_name='posts'
    )

    tags = ManyToManyField(
        Tag,
        related_name='posts',
        blank=True
    )

    title = CharField(max_length=255)
    body = TextField()

    views_count = PositiveIntegerField(default=0)

    created_at = DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title