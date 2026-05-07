from django.contrib.auth.models import User
from django.db.models import Model, ForeignKey, CASCADE
from django.db.models.constraints import UniqueConstraint
from django.db.models.fields import DateTimeField

from apps.models import Post


class Like(Model):
    user = ForeignKey(
        User,
        on_delete=CASCADE
    )

    post = ForeignKey(
        Post,
        on_delete=CASCADE,
        related_name='likes'
    )

    created_at = DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            UniqueConstraint(
                fields=['user', 'post'],
                name='unique_user_like'
            )
        ]

    def __str__(self):
        return f"{self.user.username} -> {self.post.title}"