from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    user_type=models.CharField(max_length=100)
    
class User(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    dob = models.CharField(max_length=200)
    photo = models.CharField(max_length=200)
    place = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    gender = models.CharField(max_length=200)
    
class Owner(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    dob = models.CharField(max_length=200)
    photo = models.CharField(max_length=200)
    place = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    gender = models.CharField(max_length=200)
    
class Driver(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE)  # Add this line
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    dob = models.CharField(max_length=200)
    photo = models.CharField(max_length=200)
    place = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    gender = models.CharField(max_length=200)
    license_number = models.CharField(max_length=100)
    license_proof = models.CharField(max_length=200)
    
class Boat(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE)
    boat_name = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now=True)
    license_number = models.CharField(max_length=100)
    license_proof = models.CharField(max_length=200)
    boat_capacity = models.CharField(max_length=200)
    
class Insurance(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    insurance_number = models.CharField(max_length=200)
    valid_from = models.CharField(max_length=200)
    valid_to = models.CharField(max_length=200)
    file = models.CharField(max_length=200)
    
class Trip(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    starting_point = models.CharField(max_length=200)
    ending_point = models.CharField(max_length=200)
    starting_time = models.CharField(max_length=200)
    ending_time = models.CharField(max_length=200)
    
class Stop(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    stop_name = models.CharField(max_length=200)
    arriving_time = models.CharField(max_length=200)
    
class Assigned_driver(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    
class Notification(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    notification = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now=True)
    
class Emergency_notification(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    emergency_notification = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now=True)
    
class Location(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)  
    latitude = models.CharField(max_length=200)
    longitude = models.CharField(max_length=200)
    location_address = models.CharField(max_length=200)
    time = models.CharField(max_length=200)
    
class Reserve_boat(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  
    no_seats_reserved = models.CharField(max_length=200)
    amount_paid = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now=True)
    
from django.db import models
from django.utils import timezone
from datetime import timedelta

class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ticket = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_expired = models.BooleanField(default=False)
    qr_code = models.TextField()  # To store the base64 QR code

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=2)
        super().save(*args, **kwargs)

    @property
    def is_valid(self):
        return timezone.now() <= self.expires_at and not self
    
class Complaint(models.Model):
    boat = models.ForeignKey(Boat, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  
    complaint = models.CharField(max_length=200)
    reply = models.CharField(max_length=200)
