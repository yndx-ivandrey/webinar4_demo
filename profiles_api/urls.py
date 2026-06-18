from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from profiles_api.views import HelloApiView, UserLoginApiView

urlpatterns = [
    path("hello-view/", HelloApiView.as_view()),
]

from django.urls import include
from rest_framework.routers import DefaultRouter
from profiles_api.views import HelloViewSet

router = DefaultRouter()
router.register("hello-viewset", HelloViewSet, basename="hello-viewset")
from .views import UserProfileViewSet
router.register("profile", UserProfileViewSet)
from .views import UserProfileFeedViewSet

router.register("feed", UserProfileFeedViewSet)

urlpatterns += [
    path("", include(router.urls)),
    path("login/", UserLoginApiView.as_view()),
    path("login2/", obtain_auth_token),
]
from rest_framework_simplejwt.views import TokenRefreshView, TokenObtainPairView

urlpatterns += [
    path("jwttoken/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("jwttoken/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
urlpatterns += [
    path(
        "password-reset/",
        include("django_rest_passwordreset.urls", namespace="password_reset"),
    ),
]

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
urlpatterns += [
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),

]