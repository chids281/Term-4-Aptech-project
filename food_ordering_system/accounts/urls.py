from django.urls import path  # type: ignore
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('customer/dashboard/', views.customer_dashboard_view, name='customer_dashboard'),
    path('owner/dashboard/', views.owner_dashboard_view, name='owner_dashboard'),
    path('admin/dashboard/', views.admin_dashboard_view, name='admin_dashboard'),

    path('orders/', views.orders_view, name='orders'),

    path('restaurant/<int:id>/', views.restaurant_detail_view, name='restaurant_detail')
]