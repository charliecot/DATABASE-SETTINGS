#pip install mysqlclient or
#pip install pymysql

#And then add this in your __init__.py (inside your project folder next to settings.py):

#import pymysql
#pymysql.install_as_MySQLdb()


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',   # MySQL backend
        'NAME': 'your_database_name',           # Database name
        'USER': 'your_mysql_user',              # MySQL username
        'PASSWORD': 'your_mysql_password',      # MySQL password
        'HOST': 'localhost',                    # Or your DB host, e.g., '127.0.0.1' or remote IP
        'PORT': '3306',                         # Default MySQL port
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
