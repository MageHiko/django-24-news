from rest_framework.response import Response
from rest_framework.views import APIView
from .models import News24
from .serializers import News24Serializers


class News24List(APIView):
    def get(self, request):
        queryset = News24.objects.all()
        serializer = News24Serializers(queryset, many=True)
        return Response({'news': serializer.data})