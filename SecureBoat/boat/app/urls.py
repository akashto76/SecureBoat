"""online URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('',views.index),   
    path('login/',views.login), 
    path('user_home/',views.user_home), 
    path('admin_home/',views.admin_home), 
    path('driver_home/', views.driver_home),
    path('owner_home/', views.owner_home),
    path('register/',views.register),
    path('register_owner/', views.register_owner),
    
    # -----------------------------------------OWNER-------------------------------------------------
    
    path('add_driver/', views.add_driver, name='add_driver'),
    path('view_drivers/', views.view_drivers, name='view_drivers'),
    path('edit_driver/<int:id>/', views.edit_driver, name='edit_driver'),
    path('delete_driver/<int:id>/', views.delete_driver, name='delete_driver'),
    path('add_boat/', views.add_boat, name='add_boat'),
    path('view_boats/', views.view_boats, name='view_boats'),
    path('edit_boat/<int:id>/', views.edit_boat, name='edit_boat'),
    path('delete_boat/<int:id>/', views.delete_boat, name='delete_boat'),
    path('add_trip/', views.add_trip, name='add_trip'),
    path('view_trips/', views.view_trips, name='view_trips'),
    path('edit_trip/<int:id>/', views.edit_trip, name='edit_trip'),
    path('delete_trip/<int:id>/', views.delete_trip, name='delete_trip'),
    path('add_stops/<int:trip_id>/', views.add_stops, name='add_stops'),
    path('delete_stop/<int:id>/', views.delete_stop, name='delete_stop'),
    path('add_insurance/', views.add_insurance, name='add_insurance'),
    path('view_insurances/', views.view_insurances, name='view_insurances'),
    path('edit_insurance/<int:id>/', views.edit_insurance, name='edit_insurance'),
    path('delete_insurance/<int:id>/', views.delete_insurance, name='delete_insurance'),
    path('assign_driver/', views.assign_driver, name='assign_driver'),
    path('view_assignments/', views.view_assignments, name='view_assignments'),
    path('delete_assignment/<int:id>/', views.delete_assignment, name='delete_assignment'),
    path('send_notification/', views.send_notification, name='send_notification'),
    path('view_sent_notifications/', views.view_sent_notifications, name='view_sent_notifications'),
    path('delete_notification/<int:id>/', views.delete_notification, name='delete_notification'),
    path('owner_emergency_notifications/', views.owner_emergency_notifications, name='owner_emergency_notifications'),
    path('boat_location/', views.boat_location, name='boat_location'),


    
    
    # -------------------------------------------DRIVER-------------------------------------
    
    path('driver_profile/', views.driver_profile, name='driver_profile'),
    path('driver_notifications/', views.driver_notifications, name='driver_notifications'),
    path('send_emergency/', views.send_emergency_notification, name='send_emergency'),
    path('view_sent_emergency/', views.view_sent_emergency, name='view_sent_emergency'),
    path('driver_location/', views.driver_location, name='driver_location'),
    path('driver_view_insurance/', views.driver_view_insurance, name='driver_view_insurance'),


# --------------------------USER ----------------------------------------------------

    path('process-reservation/', views.process_reservation, name='process_reservation'),
    path('view_boat_schedules/', views.view_boat_schedules, name='view_boat_schedules'),
    path('view_boat_schedules/', views.view_boat_schedules, name='view_boat_schedules'),
    path('view_ticket/<int:ticket_id>/', views.view_ticket, name='view_ticket'),
    path('my_tickets/', views.my_tickets, name='my_tickets'),  # Added this line
    path('submit_complaint/', views.submit_complaint, name='submit_complaint'),
    path('view_complaints/', views.view_complaints, name='view_complaints'),
    path('upload_image/', views.upload_image, name='upload_image'),
    path('detect_jackets', views.detect_jackets, name='detect_jackets'),


    

# ------------------------------ADMIN---------------------------------------------------
    path('admin_view_owners/', views.view_owners, name='view_owners'),
    path('admin_remove_owner/<int:owner_id>/', views.remove_owner, name='remove_owner'),
    path('admin_view_boats', views.admin_view_boats, name='admin_view_boats'),
    path('admin_remove_boat/<int:boat_id>/', views.admin_remove_boat, name='admin_remove_boat'),
    path('admin_view_drivers/', views.admin_view_drivers, name='admin_view_drivers'),
    path('admin_remove_driver/<int:driver_id>/', views.admin_remove_driver, name='admin_remove_driver'),
    path('admin_view_complaints/', views.admin_view_complaints, name='admin_view_complaints'),
    path('admin_reply_complaint/<int:complaint_id>/', views.admin_reply_complaint, name='admin_reply_complaint'),
    path('admin_edit_reply/<int:complaint_id>/', views.admin_edit_reply, name='admin_edit_reply'),
    path('admin_view_complaint_details/<int:complaint_id>/', views.admin_view_complaint_details, name='admin_view_complaint_details'),


]