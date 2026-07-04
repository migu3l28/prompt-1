from django.test import TestCase
from django.urls import reverse

from .models import Inquiry, Machine
from .views import seed_initial_machines


class MachineCatalogTests(TestCase):
    def test_seed_initial_machines_creates_ten_entries(self):
        seed_initial_machines()

        self.assertEqual(Machine.objects.count(), 10)
        self.assertTrue(Machine.objects.filter(category="retroexcavadora").exists())

    def test_home_page_lists_machines(self):
        seed_initial_machines()

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Retroexcavadora CAT 320D")

    def test_inquiry_form_creates_record(self):
        seed_initial_machines()
        machine = Machine.objects.first()

        response = self.client.post(
            reverse("machine_inquiry", args=[machine.pk]),
            {
                "full_name": "Ana Pérez",
                "email": "ana@example.com",
                "phone": "5551234567",
                "message": "Estoy interesado en comprarla.",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Inquiry.objects.filter(machine=machine).exists())
