from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # Main pages
    path('', views.home_view, name='home'),
    path('main/', views.main_view, name='main'),

    # Profiles
    path('profile/', views.profile_view, name='profile'),
    path('create_profile/', views.create_profile_view, name='create_profile'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),
    path('profile/<int:profile_id>/', views.view_other_profile, name='view_other_profile'),

    # Skill discovery
    path('discover_skills/', views.discover_skills_view, name='discover_skills'),
    path('discover_skills_explore/', views.discover_skills_explore, name='discover_skills_explore'),

    # Messages
    path('messages/', views.messages_view, name='messages'),
    path('send_message/', views.send_message, name='send_message'),
    path('chat/<str:username>/', views.chat_view, name='chat'),
    path('search_users/', views.search_users, name='search_users'),

    # Faculty
    path('faculty/dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('faculty/edit/', views.edit_faculty, name='edit_faculty'),
    path('faculty/list/', views.faculty_list, name='faculty_list'),

    # Admin login
    path('admin-login/', views.admin_login_view, name='admin_login'),

    # --- NEW: Opportunities ---
    # --- NEW: Opportunities ---
    path('opportunities/', views.opportunity_list, name='opportunity_list'),
    path('opportunities/create/', views.create_opportunity, name='create_opportunity'),  # match view name
    path('opportunities/<int:opportunity_id>/apply/', views.apply_opportunity, name='apply_opportunity'),
    path('opportunities/<int:opportunity_id>/applicants/', views.view_applicants, name='view_applicants'),

]

