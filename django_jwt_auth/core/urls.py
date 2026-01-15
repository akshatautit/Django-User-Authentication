from django.contrib import admin
from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include('accounts.urls')),  # your app APIs
#     path('api/auth/', include('dj_rest_auth.urls')),  # login/logout
#     path('api/auth/registration/', include('dj_rest_auth.registration.urls')),  # registration
#     path('api/auth/social/', include('allauth.socialaccount.urls')),  # social login
# ]
urlpatterns = [
    path('admin/', admin.site.urls),
      path('accounts/', include('allauth.urls')),
    path('api/', include('accounts.urls')),
    path('api/auth/', include('dj_rest_auth.urls')),
    path('api/auth/registration/', include('dj_rest_auth.registration.urls')),
]
