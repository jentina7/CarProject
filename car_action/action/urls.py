from .views import *
from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'auth', UserProfileViewSet, basename='user')
router.register(r'cars', CarViewSet, basename='car')
router.register(r'auctions', AuctionViewSet, basename='auction')
router.register(r'bids', BidViewSet, basename='bid')
router.register(r'feedback', FeedbackViewSet, basename='feedback')
router.register(r'rating', FeedbackViewSet, basename='rating')

urlpatterns = [
    path('', include(router.urls)),
    #
    # path("register/", RegisterView.as_view(), name="register"),
    # path("login/", CustomLoginView.as_view(), name="login"),
    # path("logout/", LogoutView.as_view(), name="logout"),
]