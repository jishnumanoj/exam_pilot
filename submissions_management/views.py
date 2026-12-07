from django.shortcuts import render,get_object_or_404

from rest_framework.generics import ListCreateAPIView,UpdateAPIView

from rest_framework.exceptions import PermissionDenied

from django.utils import timezone

from rest_framework import authentication,permissions

from submissions_management.serializers import SubmissionSerializer

from submissions_management.models import Submission

from assessment_management.models import Assessment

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