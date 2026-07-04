from django.conf import settings
from django.db import models
from django.urls import reverse


class Machine(models.Model):
    CATEGORY_CHOICES = [
        ("retroexcavadora", "Retroexcavadora"),
        ("excavadora", "Excavadora"),
        ("compactadora", "Compactadora"),
        ("camion", "Camión"),
        ("motoniveladora", "Motoniveladora"),
        ("cargador-frontal", "Cargador frontal"),
        ("cargadora-compacta", "Cargadora compacta"),
        ("dragalina", "Dragalina"),
        ("taladora-de-cadena", "Taladora de cadena"),
        ("tractor", "Tractor"),
    ]
    CONDITION_CHOICES = [
        ("nuevo", "Nuevo"),
        ("excelente", "Excelente"),
        ("bueno", "Bueno"),
        ("reparacion", "Requiere reparación"),
    ]
    STATUS_CHOICES = [
        ("disponible", "Disponible"),
        ("reservado", "Reservado"),
        ("vendido", "Vendido"),
    ]

    name = models.CharField(max_length=140)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    condition = models.CharField(max_length=30, choices=CONDITION_CHOICES, default="excelente")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="disponible")
    year = models.PositiveIntegerField(default=2020)
    hours = models.PositiveIntegerField(default=0)
    location = models.CharField(max_length=80, default="Monterrey, México")
    seller_notes = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="machines")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("machine_detail", args=[self.pk])


class Inquiry(models.Model):
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name="inquiries")
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.machine.name}"
