import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from iotapp.models import Device, Log

@method_decorator(csrf_exempt, name='dispatch')
class DeviceView(View):
    def get(self, request):
        devices = list(Device.objects.values())
        return JsonResponse(devices, safe=False)

    def post(self, request):
        data = json.loads(request.body)
        device = Device.objects.create(name=data['name'], status=data.get('status', 'active'))
        return JsonResponse({'id': device.id, 'name': device.name}, status=201)

@method_decorator(csrf_exempt, name='dispatch')
class LogView(View):
    def get(self, request):
        logs = list(Log.objects.values())
        return JsonResponse(logs, safe=False)

    def post(self, request):
        data = json.loads(request.body)
        log = Log.objects.create(device_id=data['device_id'], message=data['message'])
        return JsonResponse({'id': log.id, 'message': log.message}, status=201)