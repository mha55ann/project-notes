from rest_framework.decorators import api_view
from rest_framework.response import Response  # noqa: F401

from .models import Details, Notes  # noqa: F401
from .serializers import DetailsSerializer, NotesSerializer  # noqa: F401


@api_view(["GET", "POST", "PATCH", "DELETE"])
def details_api(request, username=None):

    # GET
    if request.method == "GET":
        if username:
            details = Details.objects.get(username=username)
            serializer = DetailsSerializer(details)  # noqa: F841

        else:
            details = Details.objects.all()
            serializer = DetailsSerializer(details, many=True)  # noqa: F841
        return Response(serializer.data)

    # post
    elif request.method == "POST":
        serializer = DetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    # patch
    elif request.method == "PATCH":
        if username:
            details = Details.objects.get(username=username)
            serializer = DetailsSerializer(details, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors)

    # Delete
    elif request.method == "DELETE":
        details = Details.objects.get(username=username)
        details.delete()

        return Response("Details deleted")
