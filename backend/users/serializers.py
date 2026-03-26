from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, 
        required=True, 
        validators=[validate_password]
    )
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password', 'password2')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
        }
    
    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError(
                {"password": "Passwords must match."}
            )
        return data
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id', 'username', 'email', 'first_name', 'last_name', 
            'phone', 'profile_image', 'bio', 'dietary_restrictions', 
            'is_newsletter_subscribed', 'created_at'
        )
        read_only_fields = ('id', 'created_at')


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'first_name', 'last_name', 'phone', 'profile_image', 
            'bio', 'dietary_restrictions', 'is_newsletter_subscribed'
        )


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(
        write_only=True, 
        required=True, 
        validators=[validate_password]
    )
    
    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect.")
        return value


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom token serializer that accepts email instead of username for login.
    """
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Safely handle field removal
        if 'username' in self.fields:
            del self.fields['username']
        # Make sure email field exists
        if 'email' not in self.fields:
            self.fields['email'] = serializers.EmailField(required=True)
    
    def validate(self, attrs):
        """
        Override validate to handle email-based authentication.
        """
        email = attrs.get('email')
        password = attrs.get('password')
        
        if not email or not password:
            raise serializers.ValidationError('Both email and password are required.')
        
        try:
            user = User.objects.get(email=email)
            if not user.is_active:
                raise serializers.ValidationError('User account is inactive.')
            if user.check_password(password):
                # Convert email to username for parent validation
                attrs['username'] = user.username
                attrs['password'] = password
                # Call parent validate which expects username
                return super().validate(attrs)
            else:
                raise serializers.ValidationError('Invalid email or password.')
        except User.DoesNotExist:
            raise serializers.ValidationError('Invalid email or password.')
        except Exception as e:
            raise serializers.ValidationError(f'Authentication error: {str(e)}') 
