from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = 'Deshabilitado en la integración: evita una segunda identidad en el ORM técnico.'

    def handle(self, *args, **opts):
        raise CommandError('La identidad institucional pertenece al dominio canónico. Para una base vacía de desarrollo, usa SIGD_DEMO=1 en el dominio Node. No siembres usuarios institucionales en sigd_control.')
