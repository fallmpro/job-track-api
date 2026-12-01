from rest_framework.routers import DefaultRouter

from .views import CompanyViewSet, FollowUpViewSet, JobApplicationViewSet

router = DefaultRouter()
router.register("companies", CompanyViewSet, basename="company")
router.register("applications", JobApplicationViewSet, basename="application")
router.register("follow-ups", FollowUpViewSet, basename="follow-up")

urlpatterns = router.urls