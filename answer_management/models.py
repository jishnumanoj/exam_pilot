from django.db import models

from submissions_management.models import Submission
from question_management.models import Question

# Create your models here.
from question_management.models import Question


class Answer(models.Model):

    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    answer = models.TextField()

    mark = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True
    )

    remark = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['submission', 'question'],
                name='unique_question_per_submission'
            )
        ]

    def __str__(self):
        return f"{self.submission.student.username} - {self.question.title}"