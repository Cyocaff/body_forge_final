import os
import random

from django.conf import settings
from django.shortcuts import render
from django.contrib.auth.models import User
from django.http import HttpResponse, FileResponse
from django.core.exceptions import PermissionDenied
from django.contrib.auth import authenticate, login

from rest_framework import viewsets, status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.authentication import SessionAuthentication, BasicAuthentication, TokenAuthentication

from .models import client, instructor, payment, class_session, client_membership, attendance, register_key
from .serializers import *


media_root = settings.MEDIA_ROOT

def handle_views(request, path):
    if not request.headers.get('Content-Type') == 'application/json':
        base_keyword = request.path.strip('/').split('/')
        path_keyword = base_keyword[0]
        path_type = ''
        if len(base_keyword) > 1:
            path_type = base_keyword[1]
        if path_keyword == 'media' and path_type == 'views':
            path = path.replace('media/','')
            path_branch = base_keyword[2]
            if path_branch == 'clients' and request.user.groups.filter(name='clients').exists():
                file_path = os.path.join(media_root, path)
                return FileResponse(open(file_path, 'rb'))
            if path_branch == 'instructors' and request.user.groups.filter(name='instructors').exists():
                file_path = os.path.join(media_root, path)
                return FileResponse(open(file_path, 'rb'))
            if path_branch == 'admins' and request.user.is_superuser:
                file_path = os.path.join(media_root, path)
                return FileResponse(open(file_path, 'rb'))
            if path_branch  == 'public' or path_branch == 'mixed':
                file_path = os.path.join(media_root, path)
                return FileResponse(open(file_path, 'rb'))
            raise PermissionDenied
            
        if request.user.groups.filter(name='clients').exists():
            return render(request, 'base.html', {'type': 'clients'})
        if request.user.groups.filter(name='instructors').exists():
            return render(request, 'base.html', {'type': 'instructors'})
        if request.user.is_superuser:
            return render(request, 'base.html', {'type': 'admins'})
        return render(request, 'base.html', {'type': 'public'})

    raise PermissionDenied

class generate_register_key(APIView):
    permission_classes = [IsAdminUser]
    def post(self, request):
        try:
            type_of_register = request.data.get('type_of_register')
            key = ''.join(str(random.randint(0, 9)) for _ in range(200))
            new_register_key = register_key.objects.create(
                key = key,
                type_of_register = type_of_register
            )
            new_register_key.save()
            serialized_data = register_key_serializer(new_register_key).data
            return Response({'type': 'success', 'detail': f'new token successfully created for the role: {type_of_register} , the key is: {key}', 'data': serialized_data})
        except Exception as e:
            return Response({'type': 'error', 'detail': f'an error has ocurred while trying to create a new register key: {e}'})
    def get(self, request):
        serialized_data = register_key_serializer(register_key.objects.all(),many=True).data
        return Response({'type': 'success', 'data': serialized_data})

        


class register_user(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        email = request.data.get("email")

        if not username or not password:
            return Response({"error": "username and password required"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "username already exists"}, status=400)

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        return Response({"message": "User created", "id": user.id}, status=status.HTTP_201_CREATED)