from rest_framework import serializers
from management.models import Doctor,User,Appoinments

class DoctorSerializer(serializers.ModelSerializer):
    dr_image = serializers.ImageField(use_url=True)

    class Meta:
        model = Doctor
        fields = ['id','dr_name','dr_qualification','dr_experience','dr_image','dr_department']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','email','password','age','gender','address','phone_number']
        
    def create(self, validated_data):
        user = User(
        email=validated_data['email'],
        name=validated_data['name'],
        age=validated_data['age'],
        gender=validated_data['gender'],
        address=validated_data['address'],
        phone_number=validated_data['phone_number'],

    )
        user.set_password(validated_data['password'])
        user.save()
        return user
    
class AppoinmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appoinments
        fields = ['doctor', 'date', 'time']
    def create(self, validated_data):
        return Appoinments.objects.create(**validated_data)

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','email','age','gender','address','phone_number']

class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','gender','address','phone_number','address','password']
    
    def update(self, instance, validated_data):
        if 'password' in validated_data:
            instance.set_password(validated_data.pop('password'))
        return super().update(instance, validated_data) 