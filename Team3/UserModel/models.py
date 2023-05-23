from django.core.validators import RegexValidator
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager , PermissionsMixin
from django.utils import timezone
from django.db import models
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint,SOFT_DELETE_CASCADE
from django.db.models import Q




class MyUserManager(BaseUserManager):
    

    def create_user(self , username ,email, password=None):
        if not username:
            raise ValueError('نام کاربری را وارد کنید')
        if not email:
            raise ValueError('Users must have an email address.')

        user = self.model(username=username, email=self.normalize_email(email))
        user.set_password(password)
        user.save()

        return user


    def create_superuser(self,username, email=None, password=None):
        # if not email:
        #     raise ValueError("User must have an email")
        if not password:
            raise ValueError("User must have a password")
        if not username:
            raise ValueError("User must have a full name")

        user = self.model(username = username,email=None)
        # user.username = username
        user.set_password(password)
        user.is_superuser=True
        user.is_admin = True
        user.is_staff = True
        user.is_active = True
        user.is_verified = True
        user.save(using=self._db)
        return user

    
    def create_staff(self ,username, email , password=None):
        user = self.create_user(email ,username, password=password)
        user.is_staff=True
        user.save(using=self._db)
        return user



class Users(AbstractBaseUser , PermissionsMixin,SafeDeleteModel): 
    _safedelete_policy = SOFT_DELETE_CASCADE
    usernamee = RegexValidator(r'^[A-Za-z0-9]+$')
    username = models.CharField(max_length=50 , db_index=True,unique=True, validators=[usernamee ], error_messages={'invalid_choice': 'INVALID!!11'})
    fname = models.CharField(max_length=50 ) 
    lname= models.CharField(max_length=50 )
    email = models.EmailField(max_length=50 ,null=True,unique=True)
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default= False) 
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now_add=True)
    date_joined = models.DateTimeField(default=timezone.now)
    is_deleted = models.BooleanField( default=False) 
    
    # class Meta:
    #     constraints = [
    #         UniqueConstraint(
    #             fields=["username","email"],
    #             condition=Q(deleted__isnull=True),
    #             name='unique_active_name'
    #         ),
    #     ]


    objects = MyUserManager()
    USERNAME_FIELD = 'username'
    REQUIRED_FIELD = ['email']
    


    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True
    
    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    def tokens(self):
        pass
    
    
    
    
