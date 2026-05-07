from django.contrib.auth.models import User
from django.db.models import Model, ForeignKey, CASCADE
from django.db.models.fields import TextField, DateTimeField

from apps.models import Post


class Comment(Model):
    user = ForeignKey(
        User,
        on_delete=CASCADE,
        related_name='comments'
    )

    post = ForeignKey(
        Post,
        on_delete=CASCADE,
        related_name='comments'
    )

    text = TextField()

    created_at = DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username