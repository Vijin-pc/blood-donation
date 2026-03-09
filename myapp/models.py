from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Hospital(models.Model):
    name=models.CharField(max_length=200)
    latitude=models.CharField(max_length=200)
    longitude=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    city=models.CharField(max_length=200)
    pincode=models.CharField(max_length=200)
    photo=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    contact_no=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    USER=models.OneToOneField(User,on_delete=models.CASCADE)


class Donor(models.Model):
    name = models.CharField(max_length=200)
    photo = models.CharField(max_length=200)
    gender = models.CharField(max_length=200)
    dob = models.DateField()
    email = models.CharField(max_length=200)
    mobile_no = models.CharField(max_length=200)
    blood_group = models.CharField(max_length=200)
    place = models.CharField(max_length=200)
    city = models.CharField(max_length=200)
    state = models.CharField(max_length=200)
    pincode = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    USER = models.OneToOneField(User,on_delete=models.CASCADE)

class Complaint(models.Model):
    date= models.DateField()
    status= models.CharField(max_length=200)
    complaint= models.CharField(max_length=200)
    reply= models.CharField(max_length=200)
    DONOR = models.ForeignKey(Donor, on_delete=models.CASCADE)

class Feedback(models.Model):
    review= models.CharField(max_length=200)
    rating= models.CharField(max_length=200)
    date= models.DateField()
    DONOR = models.ForeignKey(Donor, on_delete=models.CASCADE)

class Request(models.Model):
    unit= models.CharField(max_length=200)
    blood_group= models.CharField(max_length=200)
    patient_name= models.CharField(max_length=200,default='')
    disease= models.CharField(max_length=200,default='')
    bystander_name= models.CharField(max_length=200,default='')
    bystander_conatct_no= models.CharField(max_length=200,default='')
    place= models.CharField(max_length=200,default='')
    pincode= models.CharField(max_length=200,default='')
    date= models.DateField()
    status= models.CharField(max_length=200)
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)

class Donor_request(models.Model):
    date=models.DateTimeField()
    status=models.CharField(max_length=200)
    DONOR=models.ForeignKey(Donor,on_delete=models.CASCADE)
    REQUEST=models.ForeignKey(Request,on_delete=models.CASCADE)
