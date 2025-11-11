from rest_framework import serializers
from user.models import User
from django.contrib.auth.hashers import make_password

class RegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        
        model=User
        
        fields=['username','password','email','role']
        
        extra_kwargs={'password':{'write_only':True}}
        
    def create(self,validate_data):
        
        validate_data['password']=make_password(validate_data['password'])
        
        return User.objects.create(**validate_data)