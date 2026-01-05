
from rest_framework import serializers
from .models import UserProfile


# defined our own serializer class and inherit from base class serializer
# No DB awareness, No Auto fields
# provide Validation
# Best for: API, Reports
class Health3CheckSerializer(serializers.Serializer):

    """
    Serializer for health check POST payload
    """

    env = serializers.CharField(
        max_length=20,
        required=True,
        error_messages={
            "blank": "Environment cannot be empty",
            "required": "Environment is mandatory"
        }
    )
    version = serializers.CharField(
        max_length=10,
        required=True
    )

    # field-level validation concept
    def validate_env(self, value):
        allowed = ["local", "staging", "production"]
        if value not in allowed:
            raise serializers.ValidationError(
                "env must be local, staging, or production"
            )
        return value
    
    # object-level validation concept
    def validate(self, attrs):
        env = attrs.get("env")
        version = attrs.get("version")
        if env == "production" and version < "1.0":
            raise serializers.ValidationError(
                "Production version must be >= 1.0"
            )
        return attrs



# defined our own serializer class and inherit from base class model-serializer
# DB awareness, Auto fields
# provide Validation
# Best for: CRUD
class UserProfileSerializer(serializers.ModelSerializer):

    """
    Serializer for UserProfile model
    """

    class Meta:
        # link with model
        model = UserProfile
        # taking respective fields from given model
        fields = [
            "id",
            "email",
            "full_name",
            "is_active",
            "created_at",
        ]
        # making respective fields as read only from given model
        read_only_fields = ["created_at"]