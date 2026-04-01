from django.contrib import admin
from .models import Building, Appliance, Sensor, EnergyReading, Anomaly, Alert

admin.site.register(Building)
admin.site.register(Appliance)
admin.site.register(Sensor)
admin.site.register(EnergyReading)
admin.site.register(Anomaly)
admin.site.register(Alert)