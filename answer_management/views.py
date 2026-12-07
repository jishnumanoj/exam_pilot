from rest_framework.generics import CreateAPIView,UpdateAPIView
from rest_framework import authentication, permissions
from rest_framework.exceptions import PermissionDenied, ValidationError

from django.shortcuts import get_object_or_404

from answer_management.models import Answer
from answer_management.serializers import AnswerSerializer,AnswerEvaluationSerializer

from submissions_management.models import Submission
from question_management.models import Question

from rest_framework.exceptions import PermissionDenied


class AnswerListCreateView(CreateAPIView):

    serializer_class = AnswerSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return Answer.objects.filter(
            submission__student=self.request.user
        )

    def perform_create(self, serializer):

        if self.request.user.role != 'student':
            raise PermissionDenied("Only students can submit answers.")

        submission_id = self.kwargs.get('submission_id')

        question_id = self.kwargs.get('question_id')

        submission_obj = get_object_or_404(
            Submission,
            id=submission_id,
            student=self.request.user
        )

        if submission_obj.status != 'in_progress':
            raise ValidationError("Submission is not open.")

        question_obj = get_object_or_404(
            Question,
            id=question_id,
            assesment_id=submission_obj.assessment_id
        )

        serializer.save(
            submission=submission_obj,
            question=question_obj
        )


class AnswerEvaluationView(UpdateAPIView):

    serializer_class = AnswerEvaluationSerializer

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        if self.request.user.role != 'trainer':
            raise PermissionDenied("Only trainers can evaluate answers.")

        return Answer.objects.filter(
            submission__assessment__trainer=self.request.user
        )