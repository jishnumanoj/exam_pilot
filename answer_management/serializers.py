from answer_management.models import Answer

from rest_framework import serializers

class AnswerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Answer

        fields = '__all__'

        read_only_fields = [
            'id',
            'submission',
            'question',
            'mark',
            'remark',
            'created_at',
            'updated_at'
        ]

class AnswerEvaluationSerializer(serializers.ModelSerializer):

    mark = serializers.DecimalField(
        max_digits=6,
        decimal_places=2,
        min_value=0,
        required=True
    )

    remark = serializers.CharField(
        required=False,
        allow_blank=True
    )

    question_title = serializers.CharField(
        source='question.title',
        read_only=True
    )

    class Meta:
        model = Answer
        fields = ['mark', 'remark', 'question_title']