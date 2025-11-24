import json
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render,HttpResponse
from .models import *
from django.core.files.storage import FileSystemStorage
from datetime import timezone
from django.utils import timezone

# Create your views here.

def index(request):
    return render(request,'public/index.html')

def user_home(request):
    return render(request, 'user/user_home.html')

def admin_home(request):
    return render(request, 'admin/admin_home.html')

def driver_home(request):
    return render(request, 'driver/driver_home.html')

def owner_home(request):
    return render(request, 'owner/owner_home.html')

# Create your views here.
def login(request):
    if 'submit' in request.POST:
        username = request.POST['username']
        password = request.POST['password']
        
        if Login.objects.filter(username=username, password=password).exists():
            q = Login.objects.get(username=username, password=password)
            request.session['login_id'] = q.pk
            login_id = request.session['login_id']
            
            if q.user_type == 'admin':
                return HttpResponse(f"<script>alert('admin login success');window.location='/admin_home'</script>")
       
            elif q.user_type == 'user':
                q1 = User.objects.get(LOGIN_id=login_id)
                if q1:
                    request.session['user_id'] = q1.pk
                    return HttpResponse(f"<script>alert('User login success');window.location='/user_home'</script>")
                else:
                    return HttpResponse(f"<script>alert('invalid User login');window.location='/login'</script>")
            
            elif q.user_type == 'driver':
                q1 = Driver.objects.get(LOGIN_id=login_id)
                if q1:
                    request.session['driver_id'] = q1.pk
                    return HttpResponse(f"<script>alert('Driver login success');window.location='/driver_home'</script>")
                else:
                    return HttpResponse(f"<script>alert('invalid Driver login');window.location='/login'</script>")
            
            elif q.user_type == 'owner':
                q1 = Owner.objects.get(LOGIN_id=login_id)
                if q1:
                    request.session['owner_id'] = q1.pk
                    return HttpResponse(f"<script>alert('Owner login success');window.location='/owner_home'</script>")
                else:
                    return HttpResponse(f"<script>alert('invalid Owner login');window.location='/login'</script>")
                   
        else:
            return HttpResponse(f"<script>alert('invalid username or password');window.location='/login'</script>")
    return render(request, 'public/login.html')

def register(request):
    if 'submit' in request.POST:
            first_name = request.POST['f_name']
            last_name = request.POST['l_name']
            email = request.POST['email']
            phone = request.POST['phone']
            gender = request.POST['gender']
            dob = request.POST['dob']
            place = request.POST['place']
            post = request.POST['post']
            district = request.POST['district']
            state = request.POST['state']
            pin = request.POST['pin']
            photo = request.FILES['photo']
            username = request.POST['username']
            password = request.POST['password']

            import datetime
            date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
            fs = FileSystemStorage() 
            fp = fs.save(date, photo)

            q1=Login(username=username,password=password,user_type='user')
            q1.save()
            q2=User(first_name=first_name ,last_name=last_name , email=email , phone=phone , gender=gender , dob=dob , place=place , post=post , district=district , state=state , pin=pin , photo=fs.url(fp) , LOGIN_id=q1.pk)
            q2.save()
            return HttpResponse(""" <script> alert('Registered successfully');window.location='/register'</script>""")
    return render(request,"public/registration.html")

def register_owner(request):
    if 'submit' in request.POST:
        first_name = request.POST['f_name']
        last_name = request.POST['l_name']
        email = request.POST['email']
        phone = request.POST['phone']
        gender = request.POST['gender']
        dob = request.POST['dob']
        place = request.POST['place']
        post = request.POST['post']
        district = request.POST['district']
        state = request.POST['state']
        pin = request.POST['pin']
        photo = request.FILES['photo']
        username = request.POST['username']
        password = request.POST['password']

        import datetime
        date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
        fs = FileSystemStorage()
        photo_path = fs.save(date, photo)

        q1 = Login(username=username, password=password, user_type='owner')
        q1.save()
        q2 = Owner(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            gender=gender,
            dob=dob,
            place=place,
            post=post,
            district=district,
            state=state,
            pin=pin,
            photo=fs.url(photo_path),
            LOGIN_id=q1.pk
        )
        q2.save()
        return HttpResponse("""<script>alert('Owner Registered successfully');window.location='/register_owner'</script>""")
    return render(request, "public/owner_registration.html")


# -----------------------------------------OWNER MODULE------------------------------------------------


from django.utils import timezone
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, HttpResponse, get_object_or_404, redirect

def add_driver(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    
    if 'submit' in request.POST:
        first_name = request.POST['f_name']
        last_name = request.POST['l_name']
        email = request.POST['email']
        phone = request.POST['phone']
        gender = request.POST['gender']
        dob = request.POST['dob']
        place = request.POST['place']
        post = request.POST['post']
        district = request.POST['district']
        state = request.POST['state']
        pin = request.POST['pin']
        photo = request.FILES['photo']
        license_number = request.POST['license_number']
        license_proof = request.FILES['license_proof']
        username = request.POST['username']
        password = request.POST['password']

        import datetime
        date_photo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
        date_license = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
        fs = FileSystemStorage()
        photo_path = fs.save(date_photo, photo)
        license_path = fs.save(date_license, license_proof)

        q1 = Login(username=username, password=password, user_type='driver')
        q1.save()
        q2 = Driver(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            gender=gender,
            dob=dob,
            place=place,
            post=post,
            district=district,
            state=state,
            pin=pin,
            photo=fs.url(photo_path),
            license_number=license_number,
            license_proof=fs.url(license_path),
            LOGIN_id=q1.pk,
            owner_id=owner_id  # Link driver to owner
        )
        q2.save()
        return HttpResponse("""<script>alert('Driver Added successfully');window.location='/view_drivers'</script>""")
    return render(request, "owner/add_driver.html")

def view_drivers(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    drivers = Driver.objects.filter(owner_id=owner_id)
    return render(request, "owner/view_drivers.html", {'drivers': drivers})

def edit_driver(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver = get_object_or_404(Driver, id=id, owner_id=request.session['owner_id'])
    
    if request.method == 'POST':
        driver.first_name = request.POST['f_name']
        driver.last_name = request.POST['l_name']
        driver.email = request.POST['email']
        driver.phone = request.POST['phone']
        driver.place = request.POST['place']
        driver.post = request.POST['post']
        driver.district = request.POST['district']
        driver.state = request.POST['state']
        driver.pin = request.POST['pin']
        driver.license_number = request.POST['license_number']
        
        if 'photo' in request.FILES:
            fs = FileSystemStorage()
            photo = request.FILES['photo']
            date_photo = timezone.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
            photo_path = fs.save(date_photo, photo)
            driver.photo = fs.url(photo_path)
            
        if 'license_proof' in request.FILES:
            fs = FileSystemStorage()
            license_proof = request.FILES['license_proof']
            date_license = timezone.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
            license_path = fs.save(date_license, license_proof)
            driver.license_proof = fs.url(license_path)
            
        driver.save()
        return HttpResponse("""<script>alert('Driver Updated successfully');window.location='/view_drivers'</script>""")
    
    return render(request, "owner/edit_driver.html", {'driver': driver})

def delete_driver(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver = get_object_or_404(Driver, id=id, owner_id=request.session['owner_id'])
    login = driver.LOGIN
    login.delete()  # This will also delete the driver due to CASCADE
    return HttpResponse("""<script>alert('Driver Deleted successfully');window.location='/view_drivers'</script>""")

from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, HttpResponse, get_object_or_404
from .models import Boat

# def add_boat(request):
#     if 'owner_id' not in request.session:
#         return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
#     owner_id = request.session['owner_id']
    
#     if 'submit' in request.POST:
#         boat_name = request.POST['boat_name']
#         license_number = request.POST['license_number']
#         license_proof = request.FILES['license_proof']

#         import datetime
#         date_license = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
#         fs = FileSystemStorage()
#         license_path = fs.save(date_license, license_proof)

#         boat = Boat(
#             owner_id=owner_id,
#             boat_name=boat_name,
#             license_number=license_number,
#             license_proof=fs.url(license_path)
#         )
#         boat.save()
#         return HttpResponse("""<script>alert('Boat Added successfully');window.location='/view_boats'</script>""")
#     return render(request, "owner/add_boat.html")

# def view_boats(request):
#     if 'owner_id' not in request.session:
#         return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
#     owner_id = request.session['owner_id']
#     boats = Boat.objects.filter(owner_id=owner_id)
#     return render(request, "owner/view_boats.html", {'boats': boats})

# def edit_boat(request, id):
#     if 'owner_id' not in request.session:
#         return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
#     boat = get_object_or_404(Boat, id=id, owner_id=request.session['owner_id'])
    
#     if request.method == 'POST':
#         boat.boat_name = request.POST['boat_name']
#         boat.license_number = request.POST['license_number']
        
#         if 'license_proof' in request.FILES:
#             fs = FileSystemStorage()
#             license_proof = request.FILES['license_proof']
#             date_license = timezone.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
#             license_path = fs.save(date_license, license_proof)
#             boat.license_proof = fs.url(license_path)
            
#         boat.save()
#         return HttpResponse("""<script>alert('Boat Updated successfully');window.location='/view_boats'</script>""")
    
#     return render(request, "owner/edit_boat.html", {'boat': boat})

# def delete_boat(request, id):
#     if 'owner_id' not in request.session:
#         return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
#     boat = get_object_or_404(Boat, id=id, owner_id=request.session['owner_id'])
#     boat.delete()
#     return HttpResponse("""<script>alert('Boat Deleted successfully');window.location='/view_boats'</script>""")


def add_boat(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    
    if 'submit' in request.POST:
        boat_name = request.POST['boat_name']
        license_number = request.POST['license_number']
        boat_capacity = request.POST['boat_capacity']
        license_proof = request.FILES['license_proof']

        import datetime
        date_license = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
        fs = FileSystemStorage()
        license_path = fs.save(date_license, license_proof)

        boat = Boat(
            owner_id=owner_id,
            boat_name=boat_name,
            license_number=license_number,
            boat_capacity=boat_capacity,
            license_proof=fs.url(license_path)
        )
        boat.save()
        return HttpResponse("""<script>alert('Boat Added successfully');window.location='/view_boats'</script>""")
    return render(request, "owner/add_boat.html")

def view_boats(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    boats = Boat.objects.filter(owner_id=owner_id)
    return render(request, "owner/view_boats.html", {'boats': boats})

def edit_boat(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    boat = get_object_or_404(Boat, id=id, owner_id=request.session['owner_id'])
    
    if request.method == 'POST':
        boat.boat_name = request.POST['boat_name']
        boat.license_number = request.POST['license_number']
        boat.boat_capacity = request.POST['boat_capacity']
        
        if 'license_proof' in request.FILES:
            fs = FileSystemStorage()
            license_proof = request.FILES['license_proof']
            date_license = timezone.now().strftime("%Y%m%d-%H%M%S") + "-license.jpg"
            license_path = fs.save(date_license, license_proof)
            boat.license_proof = fs.url(license_path)
            
        boat.save()
        return HttpResponse("""<script>alert('Boat Updated successfully');window.location='/view_boats'</script>""")
    
    return render(request, "owner/edit_boat.html", {'boat': boat})

def delete_boat(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    boat = get_object_or_404(Boat, id=id, owner_id=request.session['owner_id'])
    boat.delete()
    return HttpResponse("""<script>alert('Boat Deleted successfully');window.location='/view_boats'</script>""")


from django.shortcuts import render, HttpResponse, get_object_or_404, redirect
from .models import Trip, Stop, Boat
from django.utils import timezone

def add_trip(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    boats = Boat.objects.filter(owner_id=owner_id)
    
    if 'submit' in request.POST:
        boat_id = request.POST['boat']
        starting_point = request.POST['starting_point']
        ending_point = request.POST['ending_point']
        starting_time = request.POST['starting_time']
        ending_time = request.POST['ending_time']

        trip = Trip(
            boat_id=boat_id,
            starting_point=starting_point,
            ending_point=ending_point,
            starting_time=starting_time,
            ending_time=ending_time
        )
        trip.save()
        return HttpResponse(f"""<script>alert('Trip Added successfully');window.location='/add_stops/{trip.id}'</script>""")
    
    return render(request, "owner/add_trip.html", {'boats': boats})

def view_trips(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    trips = Trip.objects.filter(boat__owner_id=owner_id)
    return render(request, "owner/view_trips.html", {'trips': trips})

def edit_trip(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    trip = get_object_or_404(Trip, id=id, boat__owner_id=owner_id)
    boats = Boat.objects.filter(owner_id=owner_id)
    
    if request.method == 'POST':
        trip.boat_id = request.POST['boat']
        trip.starting_point = request.POST['starting_point']
        trip.ending_point = request.POST['ending_point']
        trip.starting_time = request.POST['starting_time']
        trip.ending_time = request.POST['ending_time']
        trip.save()
        return HttpResponse("""<script>alert('Trip Updated successfully');window.location='/view_trips'</script>""")
    
    return render(request, "owner/edit_trip.html", {'trip': trip, 'boats': boats})

def delete_trip(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    trip = get_object_or_404(Trip, id=id, boat__owner_id=request.session['owner_id'])
    trip.delete()
    return HttpResponse("""<script>alert('Trip Deleted successfully');window.location='/view_trips'</script>""")

# Stop management
def add_stops(request, trip_id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    trip = get_object_or_404(Trip, id=trip_id, boat__owner_id=request.session['owner_id'])
    stops = Stop.objects.filter(trip_id=trip_id)
    
    if 'submit' in request.POST:
        stop_name = request.POST['stop_name']
        arriving_time = request.POST['arriving_time']

        stop = Stop(
            trip_id=trip_id,
            stop_name=stop_name,
            arriving_time=arriving_time
        )
        stop.save()
        return HttpResponse(f"""<script>alert('Stop Added successfully');window.location='/add_stops/{trip_id}'</script>""")
    
    return render(request, "owner/add_stops.html", {'trip': trip, 'stops': stops})

def delete_stop(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    stop = get_object_or_404(Stop, id=id, trip__boat__owner_id=request.session['owner_id'])
    trip_id = stop.trip_id
    stop.delete()
    return HttpResponse(f"""<script>alert('Stop Deleted successfully');window.location='/add_stops/{trip_id}'</script>""")


from django.shortcuts import render, HttpResponse, get_object_or_404
from django.core.files.storage import FileSystemStorage
from .models import Insurance, Boat
from django.utils import timezone
from datetime import datetime

def add_insurance(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    boats = Boat.objects.filter(owner_id=owner_id)
    
    if 'submit' in request.POST:
        boat_id = request.POST['boat']
        insurance_number = request.POST['insurance_number']
        valid_from = request.POST['valid_from']
        valid_to = request.POST['valid_to']
        insurance_file = request.FILES['insurance_file']

        fs = FileSystemStorage()
        filename = datetime.now().strftime("%Y%m%d-%H%M%S") + "-insurance.pdf"
        file_path = fs.save(filename, insurance_file)

        insurance = Insurance(
            boat_id=boat_id,
            insurance_number=insurance_number,
            valid_from=valid_from,
            valid_to=valid_to,
            file=fs.url(file_path)
        )
        insurance.save()
        return HttpResponse("""<script>alert('Insurance Added successfully');window.location='/view_insurances'</script>""")
    
    return render(request, "owner/add_insurance.html", {'boats': boats})

from django.shortcuts import render, HttpResponse, get_object_or_404
from django.core.files.storage import FileSystemStorage
from .models import Insurance, Boat
from django.utils import timezone
from datetime import datetime  # Change this line

def view_insurances(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    insurances = Insurance.objects.filter(boat__owner_id=owner_id)
    
    # Add status for each insurance
    current_date = timezone.now().date()
    for insurance in insurances:
        try:
            from datetime import datetime 
            valid_to_date = datetime.strptime(insurance.valid_to, '%Y-%m-%d').date()
            if valid_to_date < current_date:
                insurance.status = "Expired"
                insurance.status_class = "text-danger"
            else:
                insurance.status = "Valid"
                insurance.status_class = "text-success"
        except ValueError:
            # In case the date format is invalid
            insurance.status = "Invalid Date"
            insurance.status_class = "text-warning"
    
    return render(request, "owner/view_insurances.html", {'insurances': insurances})

def edit_insurance(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    insurance = get_object_or_404(Insurance, id=id, boat__owner_id=owner_id)
    boats = Boat.objects.filter(owner_id=owner_id)
    
    if request.method == 'POST':
        insurance.boat_id = request.POST['boat']
        insurance.insurance_number = request.POST['insurance_number']
        insurance.valid_from = request.POST['valid_from']
        insurance.valid_to = request.POST['valid_to']
        
        if 'insurance_file' in request.FILES:
            fs = FileSystemStorage()
            filename = datetime.now().strftime("%Y%m%d-%H%M%S") + "-insurance.pdf"
            file_path = fs.save(filename, request.FILES['insurance_file'])
            insurance.file = fs.url(file_path)
            
        insurance.save()
        return HttpResponse("""<script>alert('Insurance Updated successfully');window.location='/view_insurances'</script>""")
    
    return render(request, "owner/edit_insurance.html", {'insurance': insurance, 'boats': boats})

def delete_insurance(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    insurance = get_object_or_404(Insurance, id=id, boat__owner_id=request.session['owner_id'])
    insurance.delete()
    return HttpResponse("""<script>alert('Insurance Deleted successfully');window.location='/view_insurances'</script>""")


from django.shortcuts import render, HttpResponse, get_object_or_404
from .models import Assigned_driver, Boat, Driver

def assign_driver(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    boats = Boat.objects.filter(owner_id=owner_id)
    drivers = Driver.objects.filter(owner_id=owner_id)
    
    if 'submit' in request.POST:
        boat_id = request.POST['boat']
        driver_id = request.POST['driver']
        
        # Check if this boat is already assigned to this driver
        if Assigned_driver.objects.filter(boat_id=boat_id, driver_id=driver_id).exists():
            return HttpResponse("""<script>alert('This driver is already assigned to this boat');window.location='/assign_driver'</script>""")
        
        assignment = Assigned_driver(
            boat_id=boat_id,
            driver_id=driver_id
        )
        assignment.save()
        return HttpResponse("""<script>alert('Driver assigned to boat successfully');window.location='/view_assignments'</script>""")
    
    return render(request, "owner/assign_driver.html", {
        'boats': boats,
        'drivers': drivers
    })

def view_assignments(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    assignments = Assigned_driver.objects.filter(boat__owner_id=owner_id)
    return render(request, "owner/view_assignments.html", {'assignments': assignments})

def delete_assignment(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    assignment = get_object_or_404(Assigned_driver, id=id, boat__owner_id=request.session['owner_id'])
    assignment.delete()
    return HttpResponse("""<script>alert('Assignment deleted successfully');window.location='/view_assignments'</script>""")

from django.shortcuts import render, HttpResponse, get_object_or_404
from django.utils import timezone
from .models import Notification, Driver
import datetime

def send_notification(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    drivers = Driver.objects.filter(owner_id=owner_id)
    
    if 'submit' in request.POST:
        driver_ids = request.POST.getlist('drivers')  # Get multiple selected drivers
        notification_text = request.POST['notification']
        
        for driver_id in driver_ids:
            notification = Notification(
                driver_id=driver_id,
                notification=notification_text,
            )
            notification.save()
        
        return HttpResponse("""<script>alert('Notification sent successfully');window.location='/view_sent_notifications'</script>""")
    
    return render(request, "owner/send_notification.html", {'drivers': drivers})

def view_sent_notifications(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    notifications = Notification.objects.filter(
        driver__owner_id=owner_id
    ).order_by('-date')  # Most recent first
    
    return render(request, "owner/view_sent_notifications.html", {'notifications': notifications})

def delete_notification(request, id):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    notification = get_object_or_404(Notification, id=id, driver__owner_id=request.session['owner_id'])
    notification.delete()
    return HttpResponse("""<script>alert('Notification deleted successfully');window.location='/view_sent_notifications'</script>""")

def owner_emergency_notifications(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    # Get emergency notifications from drivers assigned to this owner's boats
    emergencies = Emergency_notification.objects.filter(
        driver__owner_id=owner_id
    ).order_by('-date')
    
    return render(request, "owner/emergency_notifications.html", {'emergencies': emergencies})

def boat_location(request):
    if 'owner_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    owner_id = request.session['owner_id']
    
    # Get all boats owned by this owner and their locations
    boats = Boat.objects.filter(owner_id=owner_id)
    boat_locations = []
    
    for boat in boats:
        location = Location.objects.filter(boat=boat).first()
        if location:
            boat_locations.append({
                'boat': boat,
                'location': location
            })
    
    return render(request, "owner/boat_location.html", {'boat_locations': boat_locations})



# ----------------------------------------------------DRIVER MODULE---------------------------------------

def driver_profile(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    driver = Driver.objects.get(id=driver_id)
    assigned_boats = Assigned_driver.objects.filter(driver_id=driver_id)
    
    context = {
        'driver': driver,
        'assigned_boats': assigned_boats,
    }
    return render(request, "driver/driver_profile.html", context)

def driver_notifications(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    notifications = Notification.objects.filter(driver_id=driver_id).order_by('-date')  # Most recent first
    
    return render(request, "driver/driver_notifications.html", {'notifications': notifications})

from django.utils import timezone
from .models import Emergency_notification, Driver

def send_emergency_notification(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    
    if 'submit' in request.POST:
        emergency_message = request.POST['emergency_message']
        
        notification = Emergency_notification(
            driver_id=driver_id,
            emergency_notification=emergency_message
        )
        notification.save()
        return HttpResponse("""<script>alert('Emergency notification sent successfully');window.location='/view_sent_emergency'</script>""")
    
    return render(request, "driver/send_emergency.html")

def view_sent_emergency(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    emergencies = Emergency_notification.objects.filter(driver_id=driver_id).order_by('-date')
    return render(request, "driver/view_sent_emergency.html", {'emergencies': emergencies})

def driver_location(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    
    # Get the assigned boat for this driver
    try:
        assigned_boat = Assigned_driver.objects.get(driver_id=driver_id)
        boat_id = assigned_boat.boat.id
    except Assigned_driver.DoesNotExist:
        return HttpResponse("<script>alert('No boat assigned to you');window.location='/driver_profile'</script>")
    
    # Get or initialize location for this driver
    location = Location.objects.filter(driver_id=driver_id).first()
    
    if 'update_location' in request.POST:
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        location_address = request.POST.get('location_address')
        current_time = timezone.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if location:
            # Update existing location
            location.latitude = latitude
            location.longitude = longitude
            location.location_address = location_address
            location.time = current_time
            location.save()
        else:
            # Create new location if doesn't exist
            location = Location(
                boat_id=boat_id,
                driver_id=driver_id,
                latitude=latitude,
                longitude=longitude,
                location_address=location_address,
                time=current_time
            )
            location.save()
            
        return HttpResponse("""<script>alert('Location updated successfully');window.location='/driver_location'</script>""")
    
    return render(request, "driver/location.html", {
        'location': location,
        'assigned_boat': assigned_boat
    })
    
def driver_view_insurance(request):
    if 'driver_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    driver_id = request.session['driver_id']
    
    try:
        # Get the assigned boat and its insurance
        assigned_boat = Assigned_driver.objects.get(driver_id=driver_id)
        insurance = Insurance.objects.filter(boat=assigned_boat.boat).first()
        
    except Assigned_driver.DoesNotExist:
        return HttpResponse("<script>alert('No boat assigned to you');window.location='/driver_profile'</script>")
    
    return render(request, "driver/view_insurance.html", {'insurance': insurance})




# --------------------------------------------USER MODDULE-----------------------


from django.db.models import Q
from datetime import datetime
from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404

def view_boat_schedules(request):
    trips = Trip.objects.select_related('boat').prefetch_related('stop_set').all()
    
    stop_filter = request.GET.get('stop')
    if stop_filter:
        trips = trips.filter(
            Q(starting_point__icontains=stop_filter) |
            Q(ending_point__icontains=stop_filter) |
            Q(stop__stop_name__icontains=stop_filter)
        ).distinct()
    
    date_filter = request.GET.get('date')
    if date_filter:
        try:
            search_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            trips = trips.filter(starting_time__contains=search_date.strftime('%Y-%m-%d'))
        except ValueError:
            pass
    
    return render(request, 'user/view_boat_schedules.html', {
        'trips': trips,
    })

# def process_reservation(request):
#     if 'user_id' not in request.session:
#         return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
#     if request.method == 'POST':
#         boat_id = request.POST.get('boat_id')
#         no_seats = request.POST.get('no_seats_reserved')
#         amount = int(no_seats) * 50  # ₹50 per seat
        
#         boat = get_object_or_404(Boat, id=boat_id)
        
#         # Validate seats availability
#         if int(no_seats) > int(boat.boat_capacity):
#             return HttpResponse("<script>alert('Not enough seats available!');history.back()</script>")
        
#         # Create reservation
#         Reserve_boat.objects.create(
#             boat=boat,
#             user_id=request.session['user_id'],
#             no_seats_reserved=no_seats,
#             amount_paid=amount
#         )
        
#         return HttpResponse("""
#             <script>
#                 alert('Booking confirmed successfully!');
#                 window.location='/view_boat_schedules'
#             </script>
#         """)
    
#     return redirect('view_boat_schedules')


from django.utils import timezone
from datetime import datetime, timedelta
import qrcode
import random
import string
import io
import base64
from django.shortcuts import redirect, render, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages

def generate_ticket_number(length=10):
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choices(characters, k=length))

def check_expired_tickets():
    """Marks tickets as expired if they're past their expiration time"""
    current_time = timezone.now()
    Ticket.objects.filter(
        expires_at__lt=current_time,
        is_expired=False
    ).update(is_expired=True)

def process_reservation(request):
    # First check and update expired tickets
    check_expired_tickets()
    
    if 'user_id' not in request.session:
        return HttpResponse("<script>alert('Please login first');window.location='/login'</script>")
    
    if request.method == 'POST':
        boat_id = request.POST.get('boat_id')
        no_seats = request.POST.get('no_seats_reserved')
        amount = int(no_seats) * 50  # ₹50 per seat
        
        boat = get_object_or_404(Boat, id=boat_id)
        
        # Validate seats availability
        if int(no_seats) > int(boat.boat_capacity):
            return HttpResponse("<script>alert('Not enough seats available!');history.back()</script>")
        
        # Create reservation
        reservation = Reserve_boat.objects.create(
            boat=boat,
            user_id=request.session['user_id'],
            no_seats_reserved=no_seats,
            amount_paid=amount
        )
        
        # Generate ticket number
        ticket_number = generate_ticket_number()
        
        # Current time and expiry time
        current_time = timezone.now()
        expiry_time = current_time + timedelta(hours=2)
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Add ticket details to QR code
        qr_data = {
            'ticket_number': ticket_number,
            'boat_name': boat.boat_name,
            'seats': no_seats,
            'date': current_time.strftime('%Y-%m-%d %H:%M:%S'),
            'expiry': expiry_time.strftime('%Y-%m-%d %H:%M:%S'),
            'amount': amount,
            'user': request.session.get('user_id')  # Adding user info
        }
        qr.add_data(str(qr_data))
        qr.make(fit=True)
        
        # Create QR code image
        qr_image = qr.make_image(fill_color="black", back_color="white")
        
        # Convert QR code to base64
        buffer = io.BytesIO()
        qr_image.save(buffer, format='PNG')
        qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        # Save ticket with expiration
        ticket = Ticket.objects.create(
            user_id=request.session['user_id'],
            ticket=ticket_number,
            created_at=current_time,
            expires_at=expiry_time,
            qr_code=qr_code_base64  # Store QR code in database
        )
        
        return redirect('view_ticket', ticket_id=ticket.id)
    
    return redirect('view_boat_schedules')

def view_ticket(request, ticket_id):
    if 'user_id' not in request.session:
        return redirect('login')
    
    ticket = get_object_or_404(Ticket, id=ticket_id, user_id=request.session['user_id'])
    current_time = timezone.now()
    
    # Check if ticket is expired
    if current_time >= ticket.expires_at:
        ticket.is_expired = True
        ticket.save()
        messages.error(request, 'This ticket has expired')
        return redirect('view_boat_schedules')
    
    reservation = Reserve_boat.objects.filter(
        user_id=request.session['user_id'],
        date__date=ticket.created_at.date()
    ).first()
    
    if not reservation:
        messages.error(request, 'No reservation found')
        return redirect('view_boat_schedules')
    
    context = {
        'ticket': ticket,
        'reservation': reservation,
        'qr_code': ticket.qr_code,
        'expiry_time': ticket.expires_at.strftime('%Y-%m-%d %H:%M:%S'),
        'current_time': current_time.strftime('%Y-%m-%d %H:%M:%S'),  # Fixed format string
        'is_expired': False,
    }
    
    return render(request, 'user/ticket.html', context)


# views.py
def my_tickets(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    # Check and update expired tickets
    check_expired_tickets()
    
    # Get current user's tickets with related reservations
    tickets = Ticket.objects.filter(
        user_id=request.session['user_id']
    ).order_by('-created_at')
    
    reservations = Reserve_boat.objects.filter(
        user_id=request.session['user_id']
    ).order_by('-date')

    context = {
        'tickets': tickets,
        'reservations': reservations,
        'current_time': timezone.now(),
    }
    
    return render(request, 'user/my_tickets.html', context)


def submit_complaint(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == 'POST':
        boat_id = request.POST.get('boat_id')
        complaint_text = request.POST.get('complaint')
        
        # Create complaint with pending reply
        complaint = Complaint.objects.create(
            boat_id=boat_id,
            user_id=request.session['user_id'],
            complaint=complaint_text,
            reply='Pending'  # Default reply status
        )
        
        messages.success(request, 'Complaint submitted successfully')
        return redirect('view_complaints')
        
    # Get all boats for the dropdown
    boats = Boat.objects.all()
    return render(request, 'user/submit_complaint.html', {'boats': boats})

def view_complaints(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    # Get user's complaints
    complaints = Complaint.objects.filter(
        user_id=request.session['user_id']
    ).select_related('boat').order_by('-id')  # Most recent first
    
    return render(request, 'user/view_complaints.html', {'complaints': complaints})

import cv2
import dlib
import numpy as np
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import base64
from django.http import JsonResponse
import os

def count_faces(image_path):
    # Load the image
    original_image = cv2.imread(image_path)
    if original_image is None:
        raise Exception("Could not load image. Check if the file is corrupted or in an unsupported format.")
    
    # Create a copy for processing
    image = original_image.copy()
    image_for_display = original_image.copy()
    height, width = image.shape[:2]
    
    detected_faces = []  # Store all detected face coordinates
    
    # Method 1: Using dlib's HOG-based detector
    detector_hog = dlib.get_frontal_face_detector()
    # Try different scales for better detection
    for scale in [0, 1]:  # 0 = original, 1 = upsampled once
        faces_dlib_hog = detector_hog(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), scale)
        
        for face in faces_dlib_hog:
            x, y = face.left(), face.top()
            w, h = face.right() - face.left(), face.bottom() - face.top()
            detected_faces.append(('dlib_hog', (x, y, w, h)))
            cv2.rectangle(image_for_display, (x, y), (x + w, y + h), (255, 0, 0), 2)  # Blue for dlib HOG
    
    # Method 2: Using dlib's CNN-based detector if available
    try:
        cnn_face_detector_path = "mmod_human_face_detector.dat"  # You need to download this file
        if os.path.exists(cnn_face_detector_path):
            cnn_detector = dlib.cnn_face_detection_model_v1(cnn_face_detector_path)
            faces_dlib_cnn = cnn_detector(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), 1)
            
            for face in faces_dlib_cnn:
                rect = face.rect
                x, y = rect.left(), rect.top()
                w, h = rect.right() - rect.left(), rect.bottom() - rect.top()
                detected_faces.append(('dlib_cnn', (x, y, w, h)))
                cv2.rectangle(image_for_display, (x, y), (x + w, y + h), (0, 0, 255), 2)  # Red for dlib CNN
    except Exception as e:
        print(f"CNN detector not available: {e}")
    
    # Method 3: Using Haar Cascade with optimized parameters
    face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    if not os.path.exists(face_cascade_path):
        raise Exception(f"Haar cascade file not found at: {face_cascade_path}")
    
    face_cascade = cv2.CascadeClassifier(face_cascade_path)
    gray = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    
    # Multiple parameter sets for better detection
    parameter_sets = [
        {'scaleFactor': 1.05, 'minNeighbors': 3, 'minSize': (20, 20)},
        {'scaleFactor': 1.1, 'minNeighbors': 5, 'minSize': (30, 30)},
        {'scaleFactor': 1.2, 'minNeighbors': 4, 'minSize': (25, 25)}
    ]
    
    for params in parameter_sets:
        faces_haar = face_cascade.detectMultiScale(
            gray,
            scaleFactor=params['scaleFactor'],
            minNeighbors=params['minNeighbors'],
            minSize=params['minSize'],
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        for (x, y, w, h) in faces_haar:
            detected_faces.append(('haar', (x, y, w, h)))
            cv2.rectangle(image_for_display, (x, y), (x+w, y+h), (0, 255, 0), 2)  # Green for Haar
    
    # Method 4: Try with profile face detection
    profile_cascade_path = cv2.data.haarcascades + 'haarcascade_profileface.xml'
    if os.path.exists(profile_cascade_path):
        profile_cascade = cv2.CascadeClassifier(profile_cascade_path)
        
        # Try normal and flipped image for both left and right profiles
        for flip in [False, True]:
            working_gray = gray.copy()
            if flip:
                working_gray = cv2.flip(working_gray, 1)
                
            profile_faces = profile_cascade.detectMultiScale(
                working_gray,
                scaleFactor=1.1,
                minNeighbors=3,
                minSize=(30, 30),
                flags=cv2.CASCADE_SCALE_IMAGE
            )
            
            for (x, y, w, h) in profile_faces:
                if flip:
                    x = width - x - w  # Correct x coordinate for flipped image
                
                detected_faces.append(('profile', (x, y, w, h)))
                cv2.rectangle(image_for_display, (x, y), (x+w, y+h), (255, 255, 0), 2)  # Yellow for profile

    # Method 5: Eye detection as additional face verification
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    eyes = eye_cascade.detectMultiScale(gray, 1.1, 3)
    
    for (ex, ey, ew, eh) in eyes:
        # Draw eye circles on the image
        cv2.circle(image_for_display, (ex + ew//2, ey + eh//2), eh//2, (0, 255, 255), 2)
    
    # Non-maximum suppression to avoid duplicate detections
    def iou(box1, box2):
        # Calculate the intersection over union of two boxes
        x1, y1, w1, h1 = box1
        x2, y2, w2, h2 = box2
        
        # Calculate intersection area
        xi1, yi1 = max(x1, x2), max(y1, y2)
        xi2, yi2 = min(x1 + w1, x2 + w2), min(y1 + h1, y2 + h2)
        inter_area = max(0, xi2 - xi1) * max(0, yi2 - yi1)
        
        # Calculate union area
        box1_area = w1 * h1
        box2_area = w2 * h2
        union_area = box1_area + box2_area - inter_area
        
        return inter_area / union_area if union_area > 0 else 0
    
    # Apply NMS to get unique face detections
    unique_faces = []
    methods_used = []
    
    for i, (method, face1) in enumerate(detected_faces):
        should_add = True
        for unique_face in unique_faces:
            if iou(face1, unique_face) > 0.45:  # If overlap is more than 45%, consider as the same face
                should_add = False
                break
        
        if should_add:
            unique_faces.append(face1)
            methods_used.append(method)
    
    # Draw final unique faces with thicker borders
    final_image = image_for_display.copy()
    for i, face in enumerate(unique_faces):
        x, y, w, h = face
        # Use different colors based on detection method
        color = {
            'dlib_hog': (255, 0, 0),    # Blue
            'dlib_cnn': (0, 0, 255),    # Red
            'haar': (0, 255, 0),        # Green
            'profile': (255, 255, 0)    # Yellow
        }.get(methods_used[i], (255, 0, 255))  # Default is purple
        
        cv2.rectangle(final_image, (x, y), (x+w, y+h), color, 3)
        cv2.putText(final_image, f"Face {i+1}", (x, y-10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    
    # Add detection information to the image
    methods_count = {method: 0 for method in ['dlib_hog', 'dlib_cnn', 'haar', 'profile']}
    for method in methods_used:
        methods_count[method] += 1
    
    y_offset = 30
    for method, count in methods_count.items():
        if count > 0:  # Only show methods that detected faces
            color = {
                'dlib_hog': (255, 0, 0),    # Blue
                'dlib_cnn': (0, 0, 255),    # Red
                'haar': (0, 255, 0),        # Green
                'profile': (255, 255, 0)    # Yellow
            }.get(method, (255, 0, 255))
            
            cv2.putText(final_image, f"{method}: {count}", (10, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            y_offset += 30
    
    total_unique_faces = len(unique_faces)
    cv2.putText(final_image, f"Total unique faces: {total_unique_faces}", 
               (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    # Save the processed image
    base_name = os.path.splitext(image_path)[0]
    processed_image_path = f"{base_name}_processed.jpg"
    cv2.imwrite(processed_image_path, final_image)
    
    return total_unique_faces, processed_image_path, methods_count

def upload_image(request):
    if request.method == 'POST' and request.FILES.get('image'):
        # Get the uploaded image
        image = request.FILES['image']
        fs = FileSystemStorage()
        
        try:
            # Save the uploaded image
            filename = fs.save(image.name, image)
            image_path = fs.path(filename)
            
            # Count faces and get processed image
            face_count, processed_image_path, methods_count = count_faces(image_path)
            
            # Convert processed image to base64 for displaying
            with open(processed_image_path, "rb") as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode()
            
            # Delete temporary files
            try:
                os.remove(image_path)
                os.remove(processed_image_path)
            except Exception as e:
                print(f"Error removing temporary files: {e}")
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'face_count': face_count,
                    'image': encoded_image,
                    'success': True,
                    'methods_count': methods_count
                })
                
        except Exception as e:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'error': str(e)
                })
            else:
                return render(request, 'user/upload.html', {'error': str(e)})
    
    return render(request, 'user/upload.html')




from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
import base64
from inference_sdk import InferenceHTTPClient
import os
from django.conf import settings

# Initialize the Roboflow client
CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="ewFk0fmSe5vhTQrBbrXw"  # Replace with your actual API key
)

def detect_jackets(request):
    if request.method == 'POST' and request.FILES.get('image'):
        try:
            # Get the uploaded image
            image = request.FILES['image']
            fs = FileSystemStorage()
            
            # Save the uploaded image temporarily
            filename = fs.save(image.name, image)
            image_path = fs.path(filename)
            
            # Call Roboflow API
            result = CLIENT.infer(
                image_path,
                model_id="life-jacket-kt521/2"
            )
            
            # Read the image for display
            with open(image_path, "rb") as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode()
            
            # Clean up the temporary file
            fs.delete(filename)
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'predictions': result,
                    'image': encoded_image,
                    'jacket_count': len(result.get('predictions', []))
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return render(request, 'user/detect_jackets.html')


# -------------------------------------ADMIN MODULE-----------------------------------------------


def view_owners(request):  
    # Get all owners with their login details
    owners = Owner.objects.select_related('LOGIN').all()
    
    return render(request, 'admin/view_owners.html', {'owners': owners})

def remove_owner(request, owner_id):
    try:
        # Get the owner
        owner = Owner.objects.select_related('LOGIN').get(id=owner_id)
        
        # Store login id to delete after owner
        login_id = owner.LOGIN.id
        
        # Delete owner first (this is important for foreign key constraint)
        owner.delete()
        
        # Delete the associated login
        Login.objects.filter(id=login_id).delete()
        
        messages.success(request, 'Boat owner removed successfully')
    except Owner.DoesNotExist:
        messages.error(request, 'Owner not found')
    except Exception as e:
        messages.error(request, f'Error removing owner: {str(e)}')
    
    return redirect('view_owners')


# # views.py
# def admin_view_boats(request):

#     current_time = datetime.strptime("2025-04-10 17:45:59", "%Y-%m-%d %H:%M:%S")
    
#     # Get all boats with their owner and insurance details
#     boats = Boat.objects.select_related('owner').prefetch_related('insurance_set').all()
    
#     return render(request, 'admin/admin_view_boats.html', {
#         'boats': boats,
#         'current_time': current_time,
#         'admin_username': request.session.get('username', '')
#     })

def admin_view_boats(request):
    current_time = datetime.strptime("2025-04-10 17:45:59", "%Y-%m-%d %H:%M:%S")
    
    # Get all boats with their owner, insurance details, and trip data
    boats = Boat.objects.select_related('owner').prefetch_related(
        'insurance_set', 
        'trip_set',
        'trip_set__stop_set'
    ).all()
    
    return render(request, 'admin/admin_view_boats.html', {
        'boats': boats,
        'current_time': current_time,
        'admin_username': request.session.get('username', '')
    })

def admin_remove_boat(request, boat_id):

    try:
        boat = Boat.objects.get(id=boat_id)
        boat_name = boat.boat_name  # Store name for message
        
        # This will also delete related insurance records due to CASCADE
        boat.delete()
        
        messages.success(request, f'Boat "{boat_name}" and its records have been removed successfully')
    except Boat.DoesNotExist:
        messages.error(request, 'Boat not found')
    except Exception as e:
        messages.error(request, f'Error removing boat: {str(e)}')
    
    return redirect('admin_view_boats')

def admin_view_drivers(request):
    
    # Get all drivers with their owner details
    drivers = Driver.objects.select_related('owner').all()
    
    return render(request, 'admin/admin_view_drivers.html', {
        'drivers': drivers,
        'admin_username': request.session.get('username', '')
    })

def admin_remove_driver(request, driver_id):
    
    try:
        driver = Driver.objects.get(id=driver_id)
        driver_name = f"{driver.first_name} {driver.last_name}"  # Store name for message
        
        # Delete the driver
        driver.delete()
        
        messages.success(request, f'Driver "{driver_name}" has been removed successfully')
    except Driver.DoesNotExist:
        messages.error(request, 'Driver not found')
    except Exception as e:
        messages.error(request, f'Error removing driver: {str(e)}')
    
    return redirect('admin_view_drivers')


def admin_view_complaints(request):
    
    # Get all complaints with related boat and user details
    complaints = Complaint.objects.select_related(
        'boat', 
        'boat__owner',
        'user'
    ).all().order_by('-id')  # Most recent complaints first
    
    return render(request, 'admin/admin_view_complaints.html', {
        'complaints': complaints,
        'admin_username': request.session.get('username', '')
    })

def admin_reply_complaint(request, complaint_id):
    
    if request.method == 'POST':
        reply = request.POST.get('reply')
        
        try:
            complaint = Complaint.objects.get(id=complaint_id)
            complaint.reply = reply
            complaint.save()
            
            messages.success(request, 'Reply submitted successfully')
        except Complaint.DoesNotExist:
            messages.error(request, 'Complaint not found')
        except Exception as e:
            messages.error(request, f'Error submitting reply: {str(e)}')
    
    return redirect('admin_view_complaints')

def admin_edit_reply(request, complaint_id):
    
    if request.method == 'POST':
        new_reply = request.POST.get('reply')
        
        try:
            complaint = Complaint.objects.get(id=complaint_id)
            complaint.reply = new_reply
            complaint.save()
            
            messages.success(request, 'Reply updated successfully')
        except Complaint.DoesNotExist:
            messages.error(request, 'Complaint not found')
        except Exception as e:
            messages.error(request, f'Error updating reply: {str(e)}')
    
    return redirect('admin_view_complaints')

def admin_view_complaint_details(request, complaint_id):
    try:
        complaint = Complaint.objects.select_related(
            'boat', 
            'boat__owner',
            'user'
        ).get(id=complaint_id)
        
        # Here you would render a template or return JSON,
        # depending on how you implement the front-end
        return render(request, 'admin/complaint_details_partial.html', {
            'complaint': complaint
        })
    except Complaint.DoesNotExist:
        return HttpResponse('Complaint not found', status=404)