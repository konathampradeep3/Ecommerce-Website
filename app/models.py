from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from django.core import validators
from django.forms import ValidationError
from django.urls import reverse

def check_length(self,val):
    if self.val<3 and self.val>10:
        raise ValidationError('it should be greater than 3 and less than 10')

class Profile(models.Model):
    username=models.OneToOneField(User,on_delete=models.CASCADE,validators=[check_length])
    profile_pic=models.ImageField()


class Items(models.Model):
    choice=models.CharField(primary_key=True) 
    image=models.ImageField()

    def __str__(self):
        return self.choice 
    
    def get_absolute_url(self):
        
        return reverse("Detail_view", kwargs={"pk": self.choice})
    



class Products(models.Model):
    choice=models.ForeignKey(Items,on_delete=models.CASCADE,related_name='products') 
    name=models.CharField(max_length=50) 
    price=models.DecimalField(max_digits=9,decimal_places=2)
    rating=models.FloatField(default=0)
    description=models.TextField(max_length=500)  
    image=models.ImageField()


    def __str__(self):
        return self.name
    

    def get_absolute_url(self):
        return reverse("Detail2_view", kwargs={"pk": self.pk})
    



class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.FloatField()
    image = models.ImageField()
    quantity = models.IntegerField(default=1)    
    


                                            
    

      
