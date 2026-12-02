from rest_framework import generics, permissions
from .models import Document
from .serializers import DocumentSerializer

class DocumentListCreateView(generics.ListCreateAPIView):
    serializer_class = DocumentSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Document.objects.filter(owner=self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
