from rest_framework import serializers
from .models import MobileApp

class MobileAppSerializer(serializers.ModelSerializer):

    class Meta:
        model = MobileApp
        fields = [
            'id',
            'customer_id',
            'name',
            'email',
            'category',
            'designation',
            'price',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]
        



