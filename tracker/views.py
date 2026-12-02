from rest_framework import viewsets

from .models import Company, FollowUp, JobApplication
from .serializers import (
    CompanySerializer,
    FollowUpSerializer,
    JobApplicationSerializer,

)


class CompanyViewSet(viewsets.ModelViewSet):
    serializer_class = CompanySerializer

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class JobApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = JobApplicationSerializer

    def get_queryset(self):
        return (
            JobApplication.objects.filter(owner=self.request.user)
            .select_related("company")
            .prefetch_related("follow_ups")
        )

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class FollowUpViewSet(viewsets.ModelViewSet):
    serializer_class = FollowUpSerializer

    def get_queryset(self):
        return FollowUp.objects.filter(application__owner=self.request.user)