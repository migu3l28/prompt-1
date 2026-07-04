from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .forms import InquiryForm, MachineForm, RegisterForm
from .models import Inquiry, Machine


def seed_initial_machines():
    image_map = {
        "Retroexcavadora CAT 320D": "https://upload.wikimedia.org/wikipedia/commons/8/8f/Backhoe_loader.jpg",
        "Excavadora Komatsu PC200": "https://upload.wikimedia.org/wikipedia/commons/5/5b/Excavator.jpg",
        "Compactadora Hamm 3410": "https://upload.wikimedia.org/wikipedia/commons/4/4b/Compactor.jpg",
        "Camión volquete Volvo FMX": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Volvo_FH_16_tractor_unit.jpg",
        "Motoniveladora Caterpillar 140M": "https://upload.wikimedia.org/wikipedia/commons/2/24/Grader.jpg",
        "Cargador frontal CAT 966H": "https://upload.wikimedia.org/wikipedia/commons/0/0b/Loader_%28vehicle%29.jpg",
        "Cargadora compacta Bobcat T770": "https://upload.wikimedia.org/wikipedia/commons/2/27/Bobcat_skid-steer_loader.jpg",
        "Dragalina Hitachi ZX85": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Dragline_excavator.jpg",
        "Taladora de cadena Stihl MS 881": "https://upload.wikimedia.org/wikipedia/commons/1/16/Chainsaw.jpg",
        "Tractor agrícola John Deere 6110": "https://upload.wikimedia.org/wikipedia/commons/6/64/Tractor.jpg",
    }

    if Machine.objects.exists():
        for machine in Machine.objects.filter(image_url=""):
            machine.image_url = image_map.get(machine.name, "")
            if machine.image_url:
                machine.save(update_fields=["image_url"])
        return

    admin_user, created = User.objects.get_or_create(
        username="admin",
        defaults={"email": "admin@maquinaria.com"},
    )
    if created:
        admin_user.set_password("admin12345")
        admin_user.save()

    initial_machines = [
        {"name": "Retroexcavadora CAT 320D", "category": "retroexcavadora", "description": "Equipo robusto para movimiento de tierra y excavación ligera.", "price": 245000, "condition": "excelente", "status": "disponible", "year": 2021, "hours": 5200, "location": "Monterrey, México", "image_url": "https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=900&q=80"},
        {"name": "Excavadora Komatsu PC200", "category": "excavadora", "description": "Ideal para obras medianas y servicios urbanos.", "price": 389000, "condition": "excelente", "status": "disponible", "year": 2020, "hours": 8800, "location": "Querétaro, México", "image_url": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=900&q=80"},
        {"name": "Compactadora Hamm 3410", "category": "compactadora", "description": "Compactación confiable para terracerías y pavimentos.", "price": 172000, "condition": "bueno", "status": "reservado", "year": 2019, "hours": 6400, "location": "Guadalajara, México", "image_url": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&w=900&q=80"},
        {"name": "Camión volquete Volvo FMX", "category": "camion", "description": "Gran capacidad de carga para transporte pesado.", "price": 498000, "condition": "nuevo", "status": "disponible", "year": 2023, "hours": 1100, "location": "Puebla, México", "image_url": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=900&q=80"},
        {"name": "Motoniveladora Caterpillar 140M", "category": "motoniveladora", "description": "Máquina de precisión para nivelación de caminos.", "price": 312000, "condition": "excelente", "status": "disponible", "year": 2022, "hours": 4100, "location": "Torreón, México", "image_url": "https://images.unsplash.com/photo-1489515217757-5fd1be406fef?auto=format&fit=crop&w=900&q=80"},
        {"name": "Cargador frontal CAT 966H", "category": "cargador-frontal", "description": "Potente cargador con excelente estabilidad y maniobrabilidad.", "price": 357000, "condition": "excelente", "status": "disponible", "year": 2021, "hours": 7200, "location": "Saltillo, México", "image_url": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=900&q=80"},
        {"name": "Cargadora compacta Bobcat T770", "category": "cargadora-compacta", "description": "Perfecta para espacios reducidos y trabajos de detalle.", "price": 198000, "condition": "bueno", "status": "disponible", "year": 2020, "hours": 5600, "location": "Toluca, México", "image_url": "https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&w=900&q=80"},
        {"name": "Dragalina Hitachi ZX85", "category": "dragalina", "description": "Equipo versátil para manejo de material y dragado.", "price": 221000, "condition": "excelente", "status": "disponible", "year": 2021, "hours": 3900, "location": "Aguascalientes, México", "image_url": "https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?auto=format&fit=crop&w=900&q=80"},
        {"name": "Taladora de cadena Stihl MS 881", "category": "taladora-de-cadena", "description": "Herramienta especializada para tala y mantenimiento forestal.", "price": 15900, "condition": "nuevo", "status": "disponible", "year": 2024, "hours": 120, "location": "Mérida, México", "image_url": "https://images.unsplash.com/photo-1473448912268-2022ce9509d8?auto=format&fit=crop&w=900&q=80"},
        {"name": "Tractor agrícola John Deere 6110", "category": "tractor", "description": "Tractor reforzado para tareas agrícolas y de campo.", "price": 268000, "condition": "excelente", "status": "disponible", "year": 2022, "hours": 3100, "location": "Celaya, México", "image_url": "https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=900&q=80"},
    ]

    for data in initial_machines:
        Machine.objects.create(created_by=admin_user, **data)


def home(request):
    seed_initial_machines()
    machines = Machine.objects.select_related("created_by").all()
    return render(request, "catalogo/home.html", {"machines": machines})


def machine_detail(request, pk):
    machine = get_object_or_404(Machine, pk=pk)
    inquiry_form = InquiryForm()
    return render(request, "catalogo/machine_detail.html", {"machine": machine, "inquiry_form": inquiry_form})


@login_required
def machine_create(request):
    if request.method == "POST":
        form = MachineForm(request.POST)
        if form.is_valid():
            machine = form.save(commit=False)
            machine.created_by = request.user
            machine.save()
            messages.success(request, "Maquinaria publicada correctamente.")
            return redirect("machine_detail", pk=machine.pk)
    else:
        form = MachineForm()
    return render(request, "catalogo/machine_form.html", {"form": form, "title": "Publicar máquina"})


@login_required
def machine_update(request, pk):
    machine = get_object_or_404(Machine, pk=pk)
    if machine.created_by != request.user and not request.user.is_superuser:
        messages.error(request, "No tienes permisos para editar esta máquina.")
        return redirect("home")

    if request.method == "POST":
        form = MachineForm(request.POST, instance=machine)
        if form.is_valid():
            form.save()
            messages.success(request, "Maquinaria actualizada.")
            return redirect("machine_detail", pk=machine.pk)
    else:
        form = MachineForm(instance=machine)

    return render(request, "catalogo/machine_form.html", {"form": form, "title": "Editar máquina"})


@login_required
def machine_delete(request, pk):
    machine = get_object_or_404(Machine, pk=pk)
    if machine.created_by != request.user and not request.user.is_superuser:
        messages.error(request, "No tienes permisos para eliminar esta máquina.")
        return redirect("home")

    if request.method == "POST":
        machine.delete()
        messages.success(request, "Maquinaria eliminada.")
        return redirect("dashboard")

    return render(request, "catalogo/delete_confirmation.html", {"machine": machine})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cuenta creada. Ahora puedes iniciar sesión.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "catalogo/register.html", {"form": form})


@login_required
def dashboard(request):
    seed_initial_machines()
    machines = Machine.objects.filter(created_by=request.user).select_related("created_by").order_by("-created_at")
    inquiries = Inquiry.objects.filter(machine__created_by=request.user).select_related("machine")
    total_inventory = sum((machine.price for machine in machines), Decimal("0"))
    return render(request, "catalogo/dashboard.html", {"machines": machines, "inquiries": inquiries, "total_inventory": total_inventory})


def machine_inquiry(request, pk):
    machine = get_object_or_404(Machine, pk=pk)
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.machine = machine
            inquiry.save()
            messages.success(request, "Solicitud enviada. El vendedor contactará pronto.")
            return redirect("machine_detail", pk=machine.pk)
    else:
        form = InquiryForm()

    return render(request, "catalogo/machine_detail.html", {"machine": machine, "inquiry_form": form})
