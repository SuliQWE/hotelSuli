from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_image = models.ImageField(upload_to='country_photo/')
    country_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(80)], null=True, blank=True)
    user_image = models.ImageField(upload_to='user_photo/', null=True, blank=True)
    country =models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    RoleChoices = (
        ('client', 'client') ,
        ('owner', 'owner')
    )
    user_role = models.CharField(max_length=20, choices=RoleChoices, default='client')
    phone_number = PhoneNumberField(null=True, blank=True)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    city_image = models.ImageField(upload_to='city_photo/')
    city_name = models.CharField(max_length=30)

    def __str__(self):
        return self.city_name


class Service(models.Model):
    service_image = models.ImageField(upload_to='service_photo/')
    service_name = models.CharField(max_length=30)
    def __str__(self):
        return self.service_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=50)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='hotel_city')
    street = models.CharField(max_length=100)
    postal_code = models.PositiveSmallIntegerField(verbose_name="Postal Code")
    hotel_stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    description = models.TextField()
    hotel_services = models.ManyToManyField(Service)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.hotel_name

    def avg_rating(self):
        review = self.hotel_review.all()
        if review.exists():
           return round(sum([i.rating for i in review]) / review.count(),1)
        return 0

    def count_people(self):
        return self.hotel_review.count()



class HotelImage(models.Model):
    hotel =  models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_image')
    hotel_image = models.ImageField(upload_to='hotel_photo/')

    def __str__(self):
        return f'{self.hotel},{self.hotel_image}'



class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='hotel_room')
    room_number = models.PositiveSmallIntegerField()
    price = models.PositiveSmallIntegerField()
    RoomTypeChoices = (
    ('Lux', 'Lux'),
    ('Junior', 'Junior'),
    ('Family', 'Family'),
    ('Standart', 'Standart'),
    ('Economy', 'Economy'),
    )
    room_type = models.CharField(max_length=20, choices=RoomTypeChoices)
    RoomStatus = (
    ('Busy', 'Busy'),
    ('Booked', 'Booked'),
    ('Available', 'Available'),
    )
    room_status = models.CharField(max_length=20, choices=RoomStatus)
    description = models.TextField()
    def __str__(self):
        return f'{self.hotel},{self.room_number}'

class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE,related_name='room_image')
    room_image = models.ImageField(upload_to='room_photo/')
    def __str__(self):
        return f'{self.room},{self.room_image}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_review')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 11)])
    comment = models.TextField()
    created_date=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.user},{self.hotel}'

class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.user},{self.hotel},{self.room}'