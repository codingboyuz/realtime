from rest_framework.views import APIView
from rest_framework.response import Response
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

class SendMessageAPIView(APIView):
    def post(self, request):
        message = request.data.get("message", "")
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "chat_global",
            {"type": "chat_message", "message": message}
        )
        return Response({"status": "Message sent"})
