from signal import raise_signal
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager , PermissionsMixin
from django.utils import timezone
from django.db import models
from pydantic import BaseModel , ValidationError , validator


class MyUserManager(BaseUserManager):
    def create_user(self , username ,email=None , password=None):
        if not username:
            raise ValueError('نام کاربری را وارد کنید')
        if email:
            user = self.model(username = username , email=self.normalize_email(email))
            # raise ValueError('ایمیل را وارد کنید')
        else:
            user = self.model(username = username )
        
        user.set_password(password)
        user.save(using= self._db)
        return user


    def create_superuser(self ,username , password=None):
        user=self.create_user(username , password=password)
        user.is_superuser=True
        user.is_staff= True
        user.save(using=self._db)
        return user

    
    def create_staff(self ,username, email , password=None):
        user = self.create_user(email ,username, password=password)
        user.is_staff=True
        user.save(using=self._db)
        return user



class Users(AbstractBaseUser , PermissionsMixin):
    username = models.CharField(max_length=50 , unique=True , db_index=True)
    fname = models.CharField(max_length=50 ) 
    lname= models.CharField(max_length=50 )
    email = models.EmailField(max_length=50 , unique=True )
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default= False) 
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now_add=True)
    date_joined = models.DateTimeField(default=timezone.now)
    is_deleted = models.BooleanField( default=False) 



    objects = MyUserManager()
    USERNAME_FIELD = 'username'
    REQUIRED_FIELD = []


    
    


    

 


    
    # @validator("username")
    # def username_must_not_contain(cls , Usrnm):
    #     if "@" in Usrnm :
    #         raise ValueError("Must not contain a @")
    #     return Usrnm.value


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

    
