from django.db import models

from accounts.models import User
from assessment_management.models import Assessment


class Submission(models.Model):

    STATUS_CHOICES = (
        ('started', 'Started'),
    ('completed', 'Completed'),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='started'
    )

    started_at = models.DateTimeField(auto_now_add=True)

    submitted_at = models.DateTimeField(null=True, blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'assessment'],
                name='unique_student_assessment_submission'
            )
        ]

    def __str__(self):
        return f"{self.student.username} - {self.assessment.title}"