from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView


class HealthCheckView(APIView):
    """Permet de vérifier que l'API répond (utile pour le déploiement)."""

    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"status": "ok"})
