from django.conf import settings
from django.db import models


class Company(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="companies",
    )
    name = models.CharField("nom", max_length=150)
    website = models.URLField("site web", blank=True)
    city = models.CharField("ville", max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "entreprise"
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "name"], name="unique_company_per_owner"
            ),
        ]

    def __str__(self):
        return self.name


class JobApplication(models.Model):
    class Status(models.TextChoices):
        TO_APPLY = "to_apply", "À postuler"
        APPLIED = "applied", "Envoyée"
        INTERVIEW = "interview", "Entretien"
        OFFER = "offer", "Offre reçue"
        REJECTED = "rejected", "Refusée"
        ACCEPTED = "accepted", "Acceptée"

    class ContractType(models.TextChoices):
        ALTERNANCE = "alternance", "Alternance"
        STAGE = "stage", "Stage"
        CDD = "cdd", "CDD"
        CDI = "cdi", "CDI"

    class Source(models.TextChoices):
        LINKEDIN = "linkedin", "LinkedIn"
        INDEED = "indeed", "Indeed"
        WTTJ = "wttj", "Welcome to the Jungle"
        COMPANY_SITE = "company_site", "Site de l'entreprise"
        SCHOOL = "school", "École"
        OTHER = "other", "Autre"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name="entreprise",
    )
    position = models.CharField("poste", max_length=150)
    contract_type = models.CharField(
        "type de contrat",
        max_length=20,
        choices=ContractType.choices,
        default=ContractType.ALTERNANCE,
    )
    status = models.CharField(
        "statut", max_length=20, choices=Status.choices, default=Status.TO_APPLY
    )
    source = models.CharField(max_length=20, choices=Source.choices, blank=True)
    job_url = models.URLField("lien de l'offre", blank=True)
    applied_at = models.DateField("date d'envoi", null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "candidature"

    def __str__(self):
        return f"{self.position} – {self.company}"


class FollowUp(models.Model):
    class Channel(models.TextChoices):
        EMAIL = "email", "Email"
        PHONE = "phone", "Téléphone"
        LINKEDIN = "linkedin", "LinkedIn"
        IN_PERSON = "in_person", "En personne"

    application = models.ForeignKey(
        JobApplication,
        on_delete=models.CASCADE,
        related_name="follow_ups",
        verbose_name="candidature",
    )
    date = models.DateField()
    channel = models.CharField(
        "canal", max_length=20, choices=Channel.choices, default=Channel.EMAIL
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = "relance"

    def __str__(self):
        return f"Relance du {self.date} – {self.application}"