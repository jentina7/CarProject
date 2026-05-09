from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=18)
    username = models.CharField(unique=True, max_length=32)
    ROLE_CHOICES = (
        ("администратор", "администратор"),
        ("продавец", "продавец"),
        ("покупатель", "покупатель")
    )
    user_role = models.CharField(max_length=18, choices=ROLE_CHOICES, default="покупатель")
    phone_number = PhoneNumberField(null=True, blank=True, region="KG")

    def __str__(self):
        return f"{self.first_name} - {self.last_name} - {self.username}"


class Brand(models.Model):
    brand_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.brand_name



class Car(models.Model):
    car_model = models.CharField(max_length=40)
    brand = models.ForeignKey(Brand, related_name="car_brand", on_delete=models.CASCADE)
    year = models.DateField()
    fuel_type = models.CharField(max_length=50)
    transmission = models.CharField(max_length=60)
    mileage = models.IntegerField()
    price = models.PositiveIntegerField(default=0)
    description = models.TextField()
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="car")

    def __str__(self):
        return f"{self.car_model} - {self.brand.brand_name} - {self.year}"

class Image(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="car_images")
    car_images = models.ImageField(upload_to="images/")


class Auction(models.Model):
    car_action = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="action")
    start_price = models.PositiveIntegerField(default=0)
    min_price = models.PositiveIntegerField(default=0)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    STATUS_CHOICES = (
        ("активен", "активен"),
        ("завершен", "завершен"),
        ("отменен", "отменен")
    )
    status = models.CharField(max_length=18, choices=STATUS_CHOICES, default="активен")

    def __str__(self):
        return f"{self.car_action.car_model} - {self.status}"


class Bid(models.Model):
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE, related_name="bid")
    buyer = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="bid_buyer")
    amount = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.auction.car_action.car_model


class Feedback(models.Model):
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="feedback_seller")
    buyer = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="feedback_buyer")
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1,6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.seller.username} - {self.buyer.username} - {self.rating} stars"
