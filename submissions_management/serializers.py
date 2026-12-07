from rest_framework import serializers

from submissions_management.models import Submission

class SubmissionSerializer(serializers.ModelSerializer):

  class Meta:

    model=Submission
    fields="__all__"
    read_only_fields=['id','student','assessment','started_at','updated_at','submitted_at']