from django.core.management.base import BaseCommand
from app.models import Disciplina, Sala, Instructor, Usuario, Rol
from datetime import date

class Command(BaseCommand):
    help = 'Pobla la base de datos con disciplinas de prueba'

    def handle(self, *args, **kwargs):
        # Verificar si ya existen disciplinas
        if Disciplina.objects.exists():
            self.stdout.write(self.style.WARNING('Ya existen disciplinas en la base de datos.'))
            return

        # Crear salas si no existen
        sala1, _ = Sala.objects.get_or_create(
            nombre='Sala Principal',
            defaults={'descripcion': 'Sala principal del gimnasio', 'capacidad': 30}
        )
        sala2, _ = Sala.objects.get_or_create(
            nombre='Sala de Spinning',
            defaults={'descripcion': 'Sala especializada para spinning', 'capacidad': 20}
        )
        sala3, _ = Sala.objects.get_or_create(
            nombre='Sala de Yoga',
            defaults={'descripcion': 'Sala tranquila para yoga y pilates', 'capacidad': 15}
        )

        # Crear instructores de prueba si no existen
        rol_instructor, _ = Rol.objects.get_or_create(nombre='Instructor')
        
        # Instructor 1
        if not Usuario.objects.filter(username='instructor1').exists():
            usuario_inst1 = Usuario.objects.create_user(
                username='instructor1',
                password='instructor123',
                email='instructor1@gym.com',
                nombre='Carlos',
                apellido_paterno='Pérez',
                apellido_materno='López',
                rol=rol_instructor
            )
            instructor1 = Instructor.objects.create(
                usuario=usuario_inst1,
                especialidad='Fitness y Musculación'
            )
        else:
            instructor1 = Instructor.objects.get(usuario__username='instructor1')

        # Instructor 2
        if not Usuario.objects.filter(username='instructor2').exists():
            usuario_inst2 = Usuario.objects.create_user(
                username='instructor2',
                password='instructor123',
                email='instructor2@gym.com',
                nombre='María',
                apellido_paterno='González',
                apellido_materno='Martínez',
                rol=rol_instructor
            )
            instructor2 = Instructor.objects.create(
                usuario=usuario_inst2,
                especialidad='Yoga y Pilates'
            )
        else:
            instructor2 = Instructor.objects.get(usuario__username='instructor2')

        # Crear disciplinas
        disciplinas = [
            {
                'nombre': 'CrossFit',
                'grupo': 'Funcional',
                'descripcion': 'Entrenamiento funcional de alta intensidad',
                'cupo': 25,
                'sala': sala1,
                'instructor': instructor1
            },
            {
                'nombre': 'Spinning',
                'grupo': 'Cardio',
                'descripcion': 'Ciclismo indoor con música motivadora',
                'cupo': 20,
                'sala': sala2,
                'instructor': instructor1
            },
            {
                'nombre': 'Yoga',
                'grupo': 'Mente-Cuerpo',
                'descripcion': 'Práctica de yoga para flexibilidad y relajación',
                'cupo': 15,
                'sala': sala3,
                'instructor': instructor2
            },
            {
                'nombre': 'Pilates',
                'grupo': 'Mente-Cuerpo',
                'descripcion': 'Fortalecimiento del core y mejora postural',
                'cupo': 12,
                'sala': sala3,
                'instructor': instructor2
            },
            {
                'nombre': 'Zumba',
                'grupo': 'Baile',
                'descripcion': 'Baile fitness con ritmos latinos',
                'cupo': 30,
                'sala': sala1,
                'instructor': instructor1
            },
            {
                'nombre': 'Boxeo',
                'grupo': 'Combate',
                'descripcion': 'Entrenamiento de boxeo y acondicionamiento',
                'cupo': 20,
                'sala': sala1,
                'instructor': instructor1
            },
        ]

        for disc_data in disciplinas:
            Disciplina.objects.create(**disc_data)
            self.stdout.write(self.style.SUCCESS(f'Disciplina "{disc_data["nombre"]}" creada exitosamente'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ Se crearon {len(disciplinas)} disciplinas exitosamente'))
        self.stdout.write(self.style.SUCCESS(f'✅ Se crearon {Sala.objects.count()} salas'))
        self.stdout.write(self.style.SUCCESS(f'✅ Se crearon 2 instructores de prueba'))
        self.stdout.write(self.style.SUCCESS('\nCredenciales de instructores:'))
        self.stdout.write('  - instructor1 / instructor123')
        self.stdout.write('  - instructor2 / instructor123')
