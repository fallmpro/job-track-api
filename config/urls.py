"""Routes principales du projet."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("core.urls")),
    path("api/", include("tracker.urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("api/", include("accounts.urls")),
]
