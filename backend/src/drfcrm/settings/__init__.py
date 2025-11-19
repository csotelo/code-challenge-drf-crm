# Importa la configuración base y luego anula/añade la configuración local
from split_settings.tools import include, optional

# Archivos de configuración que serán incluidos
include(
    'base.py',
    optional('local.py'), # Configuración local (ej. DEBUG=True)
)