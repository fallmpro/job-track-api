from rest_framework import serializers

from .models import Company, FollowUp, JobApplication


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ["id", "name", "website", "city", "notes", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_name(self, name):
        user = self.context["request"].user
        companies = Company.objects.filter(owner=user, name__iexact=name)
        if self.instance:
            companies = companies.exclude(pk=self.instance.pk)
        if companies.exists():
            raise serializers.ValidationError("Tu as déjà une entreprise avec ce nom.")
        return name


class FollowUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = FollowUp
        fields = ["id", "application", "date", "channel", "notes"]
        read_only_fields = ["id"]

    def validate_application(self, application):
        if application.owner != self.context["request"].user:
            raise serializers.ValidationError("Candidature introuvable.")
        return application


class JobApplicationSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source="company.name", read_only=True)
    follow_ups = FollowUpSerializer(many=True, read_only=True)

    class Meta:
        model = JobApplication
        fields = [
            "id",
            "company",
            "company_name",
            "position",
            "contract_type",
            "status",
            "source",
            "job_url",
            "applied_at",
            "notes",
            "follow_ups",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_company(self, company):
        if company.owner != self.context["request"].user:
            raise serializers.ValidationError("Entreprise introuvable.")
        return company