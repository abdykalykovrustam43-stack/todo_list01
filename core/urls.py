from rest_framework_simplejwt.views import (
    TokenObtainPairView, TokenRefreshView ,TokenRefreshView,
)


from django.contrib import admin
from django.urls import path, include

from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(
    openapi.Info(
        title="To Do List API",
        default_version='v1',
        description="API documentation",
    ),
    public=True,
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),

    path(
        'swagger/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui'
    ),
    path('login/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
]
