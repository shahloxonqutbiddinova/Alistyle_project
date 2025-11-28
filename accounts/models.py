from django.db import models

from django.contrib.auth.models import BaseUserManager, PermissionsMixin, AbstractUser


class UserManager(BaseUserManager):
    def create_user(self, username, email = None, password = None, **kwargs):
        if not username:
            raise ValueError("Username kiritish majburiy")

        email = self.normalize_email(email)
        kwargs.setdefault("is_active", True)

        user = self.model(username=username, email = email, **kwargs)
        user.set_password(password)
        user.save(using = self._db)
        return user



    def create_super(self, username, **kwargs):
        kwargs.setdefault("is_staff", True)
        kwargs.setdefault("is_superuser", True)
        kwargs.setdefault("is_active", True)

        return self.create(self, username, **kwargs)

class UserStatusChoises(models.TextChoices):
    ADMIN = ["admin", 'Admin']
    CUSTOMER = ['customer', 'Customer']
    SELLER = ['seller', 'Seller']

class User(AbstractUser, PermissionsMixin):
    fullname = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=50)
    image = models.FileField(upload_to="users")
    address = models.TextField()
    status = models.CharField(max_length=50, choices=UserStatusChoises.choices, default=UserStatusChoises.CUSTOMER)


    objects = UserManager()
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'phone']


    def save(self, *args, **kwargs):
        if self.status == UserStatusChoises.ADMIN:
            self.is_staff = True
        super().save(*args, **kwargs)