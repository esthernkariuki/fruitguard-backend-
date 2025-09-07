from rest_framework import viewsets
# from rest_framework.permissions import IsAuthenticated
from users.models import Users
from .serializers import UsersSerializer

class UsersViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UsersSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Users.objects.all()
