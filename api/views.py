from django.utils.timezone import now
from django.shortcuts import render,get_object_or_404
from rest_framework.decorators import api_view,permission_classes
from django.views.decorators.csrf import csrf_exempt
from rest_framework.permissions import AllowAny,IsAuthenticated
from management.models import Doctor,Appoinments
from .serializers import DoctorSerializer,UserSerializer,AppoinmentSerializer,ProfileSerializer,ProfileUpdateSerializer
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.status import HTTP_200_OK,HTTP_400_BAD_REQUEST,HTTP_404_NOT_FOUND,HTTP_302_FOUND
from rest_framework.authtoken.models import Token
from django.contrib.auth.forms import UserCreationForm
from management.models import User
from rest_framework import permissions

@csrf_exempt
@api_view(['GET'])
@permission_classes((AllowAny,))
def doctors_list(request):
    doctors = Doctor.objects.filter(is_enable=True)
    serializer = DoctorSerializer(doctors, many=True)
    return Response(serializer.data)


@csrf_exempt
@api_view(["POST"])
@permission_classes((permissions.AllowAny,))
def api_login(request):
    email = request.data.get("email")
    password = request.data.get("password")
    if email is None or password is None:
        return Response({'error': 'Please provide both email and password'},
                        status=HTTP_400_BAD_REQUEST)
    user = authenticate(request, username=email, password=password)
    if not user:
        return Response({'error': 'Invalid Credentials'},
                        status=HTTP_404_NOT_FOUND)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'user_id': user.id}, status=HTTP_200_OK)



@api_view(['POST'])
@permission_classes((AllowAny,))
def api_register(request):
     serializer = UserSerializer(data=request.data)
     if serializer.is_valid():
        serializer.save()
        return Response("account created successfully", status=status.HTTP_201_CREATED)
     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def profile_view(request, user_id ):
    profile = get_object_or_404(User, id = user_id)
    serializer = ProfileSerializer(profile)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_appoinment(request):
    serializer = AppoinmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def appoinments_taken(request, user_id):
    upcoming_appoinments = Appoinments.objects.filter(user__id = user_id, date__gte=now().date())
    old_appoinments = Appoinments.objects.filter(user__id = user_id, date__lt = now().date())
    if not upcoming_appoinments and not old_appoinments:
        return Response({"messege" : "No appoinments are taken"})
    
    upcoming_serializer = AppoinmentSerializer(upcoming_appoinments, many=True)
    old_serializer = AppoinmentSerializer(old_appoinments, many=True)

    return Response({
        "Active Appointments": upcoming_serializer.data,
        "Old Appointments": old_serializer.data
    })

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request, user_id):
    profile = get_object_or_404(User, id = user_id)
    serializer = ProfileUpdateSerializer(profile, data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)