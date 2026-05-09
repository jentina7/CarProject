from rest_framework import serializers
from .models import *


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["brand_name"]


class CarSerializer(serializers.ModelSerializer):
    brand = BrandSerializer()
    year = serializers.DateField(format="%Y")
    class Meta:
        model = Car
        fields = ["car_model", "brand", "year", "fuel_type", "transmission", "mileage", "price", "description", "seller"]


class AuctionSerializer(serializers.ModelSerializer):
    start_time = serializers.DateTimeField(format="%Y-%M-%d %H:%m")
    end_time = serializers.DateTimeField(format="%Y-%M-%d %H:%m")
    class Meta:
        model = Auction
        fields = ["car_action", "start_price", "min_price", "start_time", "end_time", "status"]


class BidSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bid
        fields = "__all__"


class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = "__all__"


class ImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = "__all__"