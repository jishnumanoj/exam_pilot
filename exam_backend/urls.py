"""
URL configuration for exam_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import FacultySignUpView,FacultyProfileRetrieveUpdateView,StudentSignupView,StudentRetrieveUpdateView

from assessment_management.views import AssessmentListCreateView,AssessmentRetrieveUpdateDeleteView

from question_management.views import QuestionCreateView,QuestionRetrieveUpdateDeleteView

from rest_framework.authtoken.views import ObtainAuthToken

from submissions_management.views import SubmissionListCreateView,SubmitSubmissionView,SubmissionResultView

from answer_management.views import AnswerListCreateView,AnswerEvaluationView

urlpatterns = [
    path('admin/', admin.site.urls),

    #accounts
    path('faculty/signup/',FacultySignUpView.as_view()),
    path('token/',ObtainAuthToken.as_view()),
    path('faculty/profile/',FacultyProfileRetrieveUpdateView.as_view()),
    path('student/signup/',StudentSignupView.as_view()),
    path('student/profile/',StudentRetrieveUpdateView.as_view()),

    #assessments
    path('assessments/',AssessmentListCreateView.as_view()),
    path('assessments/<int:pk>/',AssessmentRetrieveUpdateDeleteView.as_view()),

    #questions
    path('assessment/<int:pk>/questions/',QuestionCreateView.as_view()),
    path('question/<int:pk>/',QuestionRetrieveUpdateDeleteView.as_view()),

    #submissions
    path('assessment/<int:pk>/submissions/',SubmissionListCreateView.as_view()),
    path('submission/<int:pk>/submit/',SubmitSubmissionView.as_view()),
    path('submission/<int:pk>/result/',SubmissionResultView.as_view()),

    #answers
    path('submission/<int:submission_id>/question/<int:question_id>/answers/',AnswerListCreateView.as_view()),
    path('answer/<int:pk>/evaluate/',AnswerEvaluationView.as_view()),


]
