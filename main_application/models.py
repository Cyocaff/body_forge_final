from django.db import models
from django.contrib.auth.models import User

class register_key(models.Model):
    key = models.CharField(max_length=200,unique=True)
    type_of_register = models.CharField(max_length=20 ,choices=[('instructor','instructor'),('client','client')])

class profile_image(models.Model):
    user = models.OneToOneField(User,null=True,on_delete=models.CASCADE)

class payment_status_options(models.Model):
    status = models.CharField(max_length=30, unique=True)

class payment_method_options(models.Model):
    method = models.CharField(max_length=50, unique=True)

class class_names(models.Model):
    name = models.CharField(max_length=100)

class client(models.Model):
    user = models.OneToOneField(User,null=True,on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    
class instructor(models.Model):
    user = models.OneToOneField(User,null=True,on_delete=models.CASCADE)
    speciality = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    status = models.BooleanField()
    hired_date = models.DateField()
    
class payment(models.Model):
    client = models.ForeignKey(client, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.ForeignKey(payment_method_options,null=False, on_delete=models.CASCADE)
    payment_status = models.ForeignKey(payment_status_options,null=False, on_delete=models.CASCADE)

class memberships(models.Model):
    name = models.CharField(max_length=100,unique=True,null=False)
    price = models.IntegerField(null=False)
    description = models.TextField()

class client_membership(models.Model):
    payment = models.OneToOneField(payment, on_delete=models.CASCADE)
    type_of_membership = models.ForeignKey(memberships,null=False, on_delete=models.CASCADE)
    expires = models.DateField(null=False)
    belongs_to = models.ForeignKey(client, null=False, on_delete=models.CASCADE)

class class_session(models.Model):
    class_name = models.ForeignKey(class_names, null=False, on_delete=models.CASCADE)
    class_date = models.DateField(null=False)
    start_hour = models.TimeField(null=False)
    end_hour = models.TimeField(null=False)
    instructor = models.ForeignKey(instructor, on_delete=models.CASCADE)

class attendance(models.Model):
    client = models.ForeignKey(client, on_delete=models.CASCADE)
    class_session = models.ForeignKey(class_session, on_delete=models.CASCADE)
