#pip install psycopg2-binary  OR
#pip install psycopg2


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'my_local_db',       # your database name
        'USER': 'postgres',          # your postgres username (default is 'postgres')
        'PASSWORD': 'mypassword',    # your postgres password
        'HOST': '127.0.0.1',         # localhost
        'PORT': '5432',              # default PostgreSQL port
    }
}
