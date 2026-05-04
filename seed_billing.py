import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()


from healthcare.models import Patient, Doctor,Invoice

patients = list(Patient.objects.all())
doctors = list(Doctor.objects.all())


Invoice.objects.all().delete()

for i in range(30):
    Invoice.objects.create(
        patient=random.choice(patients),
        doctor=random.choice(doctors),
        amount=random.randint(200, 1500),
        is_paid=random.choice([True, False])
    )

print("Invoices seeded successfully!")