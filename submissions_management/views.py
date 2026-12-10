from django.shortcuts import render,get_object_or_404
from django.db.models import Sum
from decimal import Decimal

from rest_framework.generics import ListCreateAPIView,UpdateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework.exceptions import PermissionDenied

from django.utils import timezone

from rest_framework import authentication,permissions

from submissions_management.serializers import SubmissionSerializer

from submissions_management.models import Submission

from assessment_management.models import Assessment
from answer_management.models import Answer

# Create your views here.

class SubmissionListCreateView(ListCreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    serializer_class=SubmissionSerializer


    def get_queryset(self):

        return Submission.objects.filter(
        student=self.request.user)

    def perform_create(self,serializer):

        if self.request.user.role != 'student':
                raise PermissionDenied("Only students can create submissions.")

        assessment_id = self.kwargs.get('pk')

        assessment_obj = get_object_or_404(
            Assessment,
            id=assessment_id
        )

        serializer.save(
            student=self.request.user,
            assessment=assessment_obj
        )

class SubmitSubmissionView(UpdateAPIView):

    serializer_class = SubmissionSerializer

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    http_method_names = ['patch']

    def get_queryset(self):

        if self.request.user.role != 'student':
            raise PermissionDenied("Only students can complete submissions.")

        return Submission.objects.filter(
            student=self.request.user,
            status='started'
        )

    def perform_update(self, serializer):

        serializer.save(
            status='completed',
            submitted_at=timezone.now()
        )


class SubmissionResultView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        if request.user.role != 'student':
            raise PermissionDenied("Only students can view submission results.")

        submission = get_object_or_404(
            Submission.objects.select_related('assessment'),
            id=pk,
            student=request.user
        )

        answers = Answer.objects.filter(
            submission=submission
        ).select_related('question').order_by('question__order')

        question_count = submission.assessment.questions.count()
        answer_count = answers.count()
        ungraded_count = answers.filter(mark__isnull=True).count()

        result_ready = (
            submission.status == 'completed'
            and answer_count == question_count
            and ungraded_count == 0
        )

        # Sum ignores NULL marks, so this is the student's running subtotal
        # for answers that have already been graded.
        marks_earned_so_far = answers.aggregate(total=Sum('mark'))['total']
        marks_earned_so_far = (
            marks_earned_so_far
            if marks_earned_so_far is not None
            else Decimal('0.00')
        )

        return Response({
            'submission_id': submission.id,
            'assessment_id': submission.assessment_id,
            'submission_status': submission.status,
            'result_status': 'ready' if result_ready else 'pending',
            'total_marks': (
                str(marks_earned_so_far)
                if result_ready else None
            ),
            'marks_earned_so_far': str(marks_earned_so_far),
            'graded_answer_count': answer_count - ungraded_count,
            'ungraded_answer_count': ungraded_count,
            'question_count': question_count,
            'answers': [
                {
                    'question_id': answer.question_id,
                    'question_title': answer.question.title,
                    'mark': str(answer.mark) if answer.mark is not None else None,
                    'remark': answer.remark,
                }
                for answer in answers
            ],
        })
