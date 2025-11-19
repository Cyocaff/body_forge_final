from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    register_key,
    profile_image,
    payment_status_options,
    payment_method_options,
    class_names,
    client,
    instructor,
    payment,
    memberships,
    client_membership,
    class_session,
    attendance
)

class register_key_serializer(serializers.ModelSerializer):
    class Meta:
        model = register_key
        fields = '__all__'

    def create(self, validated_data):
        return register_key.objects.create(**validated_data)

class profile_image_serializer(serializers.ModelSerializer):
    class Meta:
        model = profile_image
        fields = '__all__'

    def create(self, validated_data):
        return profile_image.objects.create(**validated_data)

class payment_status_options_serializer(serializers.ModelSerializer):
    class Meta:
        model = payment_status_options
        fields = '__all__'

    def create(self, validated_data):
        return payment_status_options.objects.create(**validated_data)

class payment_method_options_serializer(serializers.ModelSerializer):
    class Meta:
        model = payment_method_options
        fields = '__all__'

    def create(self, validated_data):
        return payment_method_options.objects.create(**validated_data)

class class_names_serializer(serializers.ModelSerializer):
    class Meta:
        model = class_names
        fields = '__all__'

    def create(self, validated_data):
        return class_names.objects.create(**validated_data)

class client_serializer(serializers.ModelSerializer):
    class Meta:
        model = client
        fields = '__all__'

    def create(self, validated_data):
        return client.objects.create(**validated_data)

class instructor_serializer(serializers.ModelSerializer):
    class Meta:
        model = instructor
        fields = '__all__'

    def create(self, validated_data):
        return instructor.objects.create(**validated_data)

class payment_serializer(serializers.ModelSerializer):
    class Meta:
        model = payment
        fields = '__all__'

    def create(self, validated_data):
        return payment.objects.create(**validated_data)

class memberships_serializer(serializers.ModelSerializer):
    class Meta:
        model = memberships
        fields = '__all__'

    def create(self, validated_data):
        return memberships.objects.create(**validated_data)

class client_membership_serializer(serializers.ModelSerializer):
    class Meta:
        model = client_membership
        fields = '__all__'

    def create(self, validated_data):
        return client_membership.objects.create(**validated_data)

class class_session_serializer(serializers.ModelSerializer):
    class Meta:
        model = class_session
        fields = '__all__'

    def create(self, validated_data):
        return class_session.objects.create(**validated_data)

class attendance_serializer(serializers.ModelSerializer):
    class Meta:
        model = attendance
        fields = '__all__'

    def create(self, validated_data):
        return attendance.objects.create(**validated_data)
