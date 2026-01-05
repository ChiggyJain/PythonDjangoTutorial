
from django.urls import path
from . import views
from .views import UserViewSet
from rest_framework.routers import DefaultRouter


urlpatterns = [
    
    # here view is python file and health_check is callable function of our defined function
    # Function-Based view of django concept
    # handling http-methods GET
    path("health/", views.health_check),

    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET
    # APIView when I need full control over request flow or business logic.
    path("health1/", views.Health1CheckAPIView.as_view()),
    
    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET
    # APIView when I need full control over request flow or business logic.
    path("health2/", views.Health2CheckAPIView.as_view()),

    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET
    # APIView when I need full control over request flow or business logic.
    path("health3/", views.Health3CheckAPIView.as_view()),    

    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods POST
    # APIView when I need full control over request flow or business logic.
    # path("users/", views.UserCreateAPIView.as_view()),


    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling two http-methods GET
    # APIView when I need full control over request flow or business logic.
    # path("users/list/", views.UserListAPIView.as_view()),

    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET, PUT, PATCH, DELETE
    # APIView when I need full control over request flow or business logic.
    # path("users/<int:user_id>/", views.UserDetailAPIView.as_view()),


    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET, POST
    # APIView when I need full control over request flow or business logic.
    # path("users/", views.UserListCreateAPIView.as_view()),


    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET, PUT, PATCH, DELETE
    # # GenericAPIView with mixins to reduce boilerplate for standard CRUD
    # path("users/<int:user_id>/", views.UserDetailAPIView2.as_view()),


    # class-based view concept of DRF and HealthCheckAPIView.as_view() =>
    # it is used internally Django disptach method to identify callalble function based on Http-Method
    # handling http-methods GET, POST
    # # GenericAPIView with mixins to reduce boilerplate for standard CRUD
    # path("users/", views.UserListCreateAPIView2.as_view()),



]


# Router = automatic URL generator for ViewSets
# Instead of manually writing URLs for: list, create, delete, get etc

# A URL factory that knows how to convert a ViewSet into REST URLs.
router = DefaultRouter()
# r'users': URL prefix → /users/
# UserViewSet: Class containing actions (list, create, etc.)
# basename="users": Name used for URL reversing
router.register(r"users", UserViewSet, basename="users")
# url-pattern list is now extended
urlpatterns.extend(router.urls)