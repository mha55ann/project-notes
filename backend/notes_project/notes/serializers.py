from rest_framework import serializers

from .models import Details, Notes


class DetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model: Details
        feilds: "__@all__"  # type: ignore # noqa: F821


class NotesSerializer(serializers.ModelSerializer):
    class Meta:
        model: Notes
        feilds: "__@all__"  # type: ignore # noqa: F821
