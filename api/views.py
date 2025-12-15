from django.shortcuts import render
from rest_framework.views import APIView 
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from . models import Item
from . serializer import IteamSerializer
from . permissions import IsOwnerOrReadOnly
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# Create your views here.

'''class ItemList(APIView):
    def get(self,request):
        items = Item.objects.all()
        serializer = IteamSerializer(items,many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = IteamSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
class ItemDetail(APIView):
    def get(self,request,pk):
        item = Item.objects.get(pk=pk)
        serializer = IteamSerializer(item)
        return Response(serializer.data)
    
    def put(self,request,pk):
        item = Item.objects.get(pk=pk)
        serializer = IteamSerializer(item,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)
    
    def delete(self,request,pk):
        item = Item.objects.get(pk=pk)
        item.delete()
        return Response(status=204)'''

class ItemView(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = IteamSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filterset_fields = ['name']
    search_fields = ['name']
    ordering_fields = ['created']

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)