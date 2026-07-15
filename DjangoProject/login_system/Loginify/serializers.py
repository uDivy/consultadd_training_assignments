from rest_framework import serializers
from .models import UserDetails

class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = ['Username', 'Email', 'Password']
        extra_kwargs = {
            'Password': {
                'write_only': True,
                'required': False,
                'allow_blank': True
            }
        }
