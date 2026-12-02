from django.shortcuts import render
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import MyUser
from .serializers import MyUserSerializers
from products.models import Cart
# Create your views here.


@api_view(['POST'])
def register(request):
    serializer = MyUserSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        if not request.session.session_key:
            request.session.create()
        cart = Cart.objects.create(user=None, session_key=request.session.session_key)
        return Response({'OK': 'user added !', 'session key': request.session.session_key})
    else:
        return Response(serializer.errors)


@api_view(['PATCH'])
def update(request, pk):
    if request.user.is_authenticated:
        user = request.user

        serializer = MyUserSerializers(instance=user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'200': f'saved{user.username}, {request.data.get("username")}'})
        else:
            return Response(serializer.errors)
    else:
        return Response({'404': 'user not auth'})

@api_view(['GET'])
def check_token(request):
    authentication_classes = [TokenAuthentication]
    user = request.user
    return Response({'user': user.username})

@api_view(['GET'])
def auth(request):
    if request.user.is_authenticated:
        userSerialize = MyUserSerializers(instance=request.user)
        return Response({'information': userSerialize.data})
    else:
        return Response({'404': 'user not auth'})