
from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import Health3CheckSerializer
from .serializers import UserProfileSerializer
from .models import UserProfile
from django.shortcuts import get_object_or_404
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    ListModelMixin, 
    CreateModelMixin
)
from rest_framework.mixins import (
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
)
from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.permissions import AllowAny


"""
API endpoints (controllers)
Should be thin
"""

# function based view as django standard concept

def health_check(request):

    """
    Health check endpoint for users service
    """

    if request.method != "GET":
        return JsonResponse(
            {"error": "Method not allowed"},
            status=405
        )
    
    # Converts Python dict → JSON
    response_data = {
        "method": request.method,
        "path": request.path,
        "query_params": dict(request.GET),
        "headers": dict(request.headers),
    }
    return JsonResponse(
        response_data,
        status=200
    )


# django rest concept view based on class
# APIView when I need full control over request flow or business logic.

class Health1CheckAPIView(APIView):

    # end user can access this url without authentication
    permission_classes = [AllowAny]

    """
    DRF-based health check endpoint
    """

    # handling http-get-method
    def get(self, request):
        return Response(
            {"status": "ok", "service": "users"},
            status=status.HTTP_200_OK
        )


# drf class based view
# APIView when I need full control over request flow or business logic.

class Health2CheckAPIView(APIView):

    # end user can access this url without authentication
    permission_classes = [AllowAny]

    # handling http-post-method
    def post(self, request):
        return Response({
            "query_params": request.query_params,
            "data": request.data,
        })
    

# drf class based view
# APIView when I need full control over request flow or business logic.

class Health3CheckAPIView(APIView):

    # end user can access this url without authentication
    permission_classes = [AllowAny]
    
    # handling http-post-method
    def post(self, request):
        
        # here we have use normal serializer for input data validation
        serializer = Health3CheckSerializer(data=request.data)

        # DRF handles HTTP 400 automatically If validation is failed
        # serializer.is_valid(raise_exception=True)
        
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        validated_data = serializer.validated_data
        return Response(
            {
                "status": "received",
                "data": validated_data
            },
            status=status.HTTP_201_CREATED
        )    
    

# drf class based view
# APIView when I need full control over request flow or business logic.

class UserCreateAPIView(APIView):

    """
    Create a new user profile
    """

    # handling http-post-method
    def post(self, request):
        # here we have use model serializer for input data validation + inserting the data into sqlite-DB
        serializer = UserProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserProfileSerializer(user).data, # converting ORM objects into JSON
            status=status.HTTP_201_CREATED
        )



# drf class based view
# APIView when I need full control over request flow or business logic.

class UserListAPIView(APIView):

    """
    List all active users
    """

    # handling http-get-method
    def get(self, request):
        # extracting those records whose user is active only
        # returning ORM QuerySet, Lazy execution
        queryset = UserProfile.objects.filter(is_active=True)
        # here we have passed queryset into model-serializer
        serializer = UserProfileSerializer(
            queryset,
            many=True # QuerySet / list
        )
        return Response(
            serializer.data, # converting ORM objects into JSON
            status=status.HTTP_200_OK
        )


# drf class based view
# APIView when I need full control over request flow or business logic.

class UserDetailAPIView(APIView):

    """
    GET    /users/{id}/   → retrieve user
    PUT    /users/{id}/   → full update
    PATCH  /users/{id}/   → partial update
    DELETE /users/{id}/   → soft delete
    """


    def get_object(self, user_id):
        return get_object_or_404(
            UserProfile,
            id=user_id,
            is_active=True
        )

    # handling http get method
    def get(self, request, user_id):
        # if no single object found then raise 404 http exception
        user = self.get_object(user_id)
        # passed single-user-object into model-serializer
        serializer = UserProfileSerializer(user)
        return Response(
            serializer.data, # converting ORM objects into JSON
            status=status.HTTP_200_OK
        )


    # handling http put method
    def put(self, request, user_id):
        # if no single object found then raise 404 http exception
        user = self.get_object(user_id)
        # passed single-user-object into model-serializer with updating-data from request body
        serializer = UserProfileSerializer(
            user,
            data=request.data
        )
        # if request body data is valid then saved into db
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

    # handling http patch method
    def patch(self, request, user_id):
        # if no single object found then raise 404 http exception
        user = self.get_object(user_id)
        # passed single-user-object into model-serializer with updating-data from request body
        serializer = UserProfileSerializer(
            user,
            data=request.data,
            # Allows missing fields, Updates only provided keys, Prevents accidental overwrite
            partial=True
        )
        # if request body data is valid then saved into db
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

    # handling http delete method
    def delete(self, request, user_id):
        # if no single object found then raise 404 http exception
        user = self.get_object(user_id)
        # updating specific fields into DB
        user.is_active = False
        user.save(update_fields=["is_active"])
        return Response(
            {"detail": "User deactivated successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    



# drf class based view
# APIView when I need full control over request flow or business logic.

class UserListCreateAPIView(APIView):

    """
    List all active users
    """

    # handling http-get-method
    def get(self, request):
        # extracting those records whose user is active only
        # returning ORM QuerySet, Lazy execution
        queryset = UserProfile.objects.filter(is_active=True)
        # here we have passed queryset into model-serializer
        serializer = UserProfileSerializer(
            queryset,
            many=True # QuerySet / list
        )
        return Response(
            serializer.data, # converting ORM objects into JSON
            status=status.HTTP_200_OK
        )
    

    """
    Create a new user profile
    """

    # handling http-post-method
    def post(self, request):
        # here we have use model serializer for input data validation + inserting the data into sqlite-DB
        serializer = UserProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserProfileSerializer(user).data, # converting ORM objects into JSON
            status=status.HTTP_201_CREATED
        )



# drf class based view
# using the concept GenericAPIView (Knows about ORM + Knows about serializer + Knows request context)
# it is totally different from APIView
# GenericAPIView with mixins to reduce boilerplate for standard CRUD
class UserListCreateAPIView2(
    GenericAPIView,
    ListModelMixin,
    CreateModelMixin,
):
    
    """
    GET  /users/  → list users
    POST /users/  → create user
    """

    # returning query set from model and declare class-variable of this view
    queryset = UserProfile.objects.filter(is_active=True)
    # declare class-variable of this view and telling this view is model serializer class
    serializer_class = UserProfileSerializer

    # handling http get method
    def get(self, request, *args, **kwargs):
        # self.list is a method of ListModelMixin
        # inside the function do manually work like fetching the daata from model and converting into the serializer concept
        # Calls get_queryset(), Serializes with many=True, Return the Response
        return self.list(request, *args, **kwargs)

    # handling http post method
    def post(self, request, *args, **kwargs):
        # self.create is a method of CreatModelMixIn
        # inside the function do manually work input data validation + creating records into db via model etc
        # Validates serializer, Calls serializer.save(), Returns HTTP 201
        return self.create(request, *args, **kwargs)
    


# drf class based view
# using the concept GenericAPIView (Knows about ORM + Knows about serializer + Knows request context)
# it is totally different from APIView
# GenericAPIView with mixins to reduce boilerplate for standard CRUD
class UserDetailAPIView2(
    GenericAPIView,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
):
    
    """
    GET    /users/{id}/
    PUT    /users/{id}/
    PATCH  /users/{id}/
    DELETE /users/{id}/
    """

    # returning query set from model and declare class-variable of this view
    queryset = UserProfile.objects.filter(is_active=True)
    # declare class-variable of this view and telling this view is model serializer class
    serializer_class = UserProfileSerializer
    # declare class-variable of this view. Maps model field
    lookup_field = "id"
    # declare class-variable of this view. Maps URL param
    lookup_url_kwarg = "user_id"

    # handling http get method
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    # handling http put method
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    # handling http patch method
    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    # handling http delete method
    def delete(self, request, *args, **kwargs):
        # Default DestroyModelMixin → physical delete ❌
        # so we Overriding. We want soft delete ✅
        instance = self.get_object()
        instance.is_active = False
        instance.save(update_fields=["is_active"])
        return Response(status=204)




# User ViewSet (CRUD with Soft Delete)
# CRUD resource, router-driven

class UserViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    GenericViewSet,
):
    
    """
    UserProfile CRUD APIs
    GET     /users/           -> list users
    POST    /users/           -> create user
    GET     /users/{id}/      -> retrieve user
    PUT     /users/{id}/      -> full update
    PATCH   /users/{id}/      -> partial update
    DELETE  /users/{id}/      -> soft delete
    """

    queryset = UserProfile.objects.filter(is_active=True)
    serializer_class = UserProfileSerializer
    lookup_field = "id"

    def destroy(self, request, pk=None):
        """
        Soft delete user (is_active = False)
        """
        user = get_object_or_404(
            UserProfile,
            id=pk,
            is_active=True
        )
        user.is_active = False
        user.save(update_fields=["is_active"])
        return Response(
            {"detail": "User deactivated successfully"},
            status=status.HTTP_204_NO_CONTENT
        )

