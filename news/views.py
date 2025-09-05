from django.shortcuts import get_object_or_404, render
from .serializers import NewsSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import News
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.authtoken.models import Token
from rest_framework.generics import  RetrieveUpdateDestroyAPIView, ListCreateAPIView




class CreateandListAPIView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        news = News.objects.all()
        serializer = NewsSerializer(news, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = NewsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def delete(self, request):
        all_news = News.objects.all()
        all_news.delete()
        return Response("news successfully deleted", status=status.HTTP_204_NO_CONTENT)

    def post(self, request):
        serializer = NewsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)
        
    def put(self, request, slug):
        news = get_object_or_404(News, slug=slug)
        serializer= NewsSerializer(news, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def put(self, request, slug):
        news= get_object_or_404(News, slug=slug)
        serializer = NewsSerializer(news, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)

    def delete(self, request, slug):
        news = get_object_or_404(news, slug=slug)
        news.delete()
        return Response("news has been succesfully deleted", status=status.HTTP_204_NO_CONTENT)


class CreateAndListNews(ListCreateAPIView):
    queryset = News.objects.all()           #ListCreateAPIView
    serializer_class=NewsSerializer
# 

class ListUpdateandDestroysNews(RetrieveUpdateDestroyAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    lookup_field = "slug"    