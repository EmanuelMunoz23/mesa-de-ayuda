DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'tiquetmesa',
        'USER': 'root',              # el usuario con el que entras en Workbench
        'PASSWORD': "",   # la clave de ese usuario
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}