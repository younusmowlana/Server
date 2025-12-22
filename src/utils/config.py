import os
from dotenv import load_dotenv

load_dotenv(verbose=True)


class Config(object):
    """
    Default environment configuration
    """
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY')
    CLIENT_SECRET = os.environ.get('CLIENT_SECRET')
    CLIENT_ID = os.environ.get('CLIENT_ID')
    AUTHORITY = os.environ.get('AUTHORITY')
    TENANT_ID = os.environ.get('TENANT_ID')
    SECRET_KEY = os.environ.get('SECRET_KEY')
    DOMAIN = os.environ.get('DOMAIN')
    WEB_LINK = os.environ.get('WEB_LINK')
    # TENANT_WHITELIST = os.environ.get('TENANT_WHITELIST').split(',') # Limit access to users within whitelisted tenants
    APPINSIGHTS_INSTRUMENTATIONKEY = os.environ.get(
        'APPINSIGHTS_INSTRUMENTATIONKEY')
    SQLALCHEMY_TRACK_MODIFICATIONS = os.environ.get('SQLALCHEMY_TRACK_MODIFICATIONS')
    EMAIL_SALT = os.environ.get('EMAIL_SALT')
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = os.environ.get('MAIL_PORT')
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS').lower() in ('true', '1', 't', 'y', 'yes')
    MAIL_USE_SSL = os.environ.get('MAIL_USE_SSL').lower() in ('true', '1', 't', 'y', 'yes')
    AZURE_BLOB_STORAGE_NAME = os.environ.get('AZURE_BLOB_STORAGE_NAME')
    AZURE_BLOB_STORAGE_KEY = os.environ.get('AZURE_BLOB_STORAGE_KEY')
    AZURE_BLOB_STORAGE_NAME_MANAGE = os.environ.get('AZURE_BLOB_STORAGE_NAME_MANAGE')
    AZURE_BLOB_STORAGE_KEY_MANAGE = os.environ.get('AZURE_BLOB_STORAGE_KEY_MANAGE')
    MERCHANT_ID = os.environ.get('MERCHANT_ID')
    API_USERNAME = os.environ.get('API_USERNAME')
    API_PASSWORD = os.environ.get('API_PASSWORD')
    PAYMENT_RETURN_URL = os.environ.get('PAYMENT_RETURN_URL')
    COMBANK_URI = os.environ.get('COMBANK_URI')
    STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')
    WEBHOOK_ENDPOINT_SECRET = os.environ.get('WEBHOOK_ENDPOINT_SECRET')
    MOBILE_PASSWORD = os.environ.get('MOBILE_PASSWORD')
    EDSIDER_LOGO = os.environ.get('EDSIDER_LOGO')
    EDFOCI_LOGO = os.environ.get('EDFOCI_LOGO')
    EDFOCI_MAIL_USERNAME = os.environ.get('EDFOCI_MAIL_USERNAME')
class Development(Config):
    """
    Development environment configuration
    """
    DEBUG = True
    TESTING = False
    SERVER_IP = '127.0.0.1'
    SQLALCHEMY_DATABASE_URI = 'postgresql://' \
                              + os.environ.get('DB_USERNAME') + ':' \
                              + os.environ.get('DB_PASSWORD') + '@' \
                              + os.environ.get('DB_HOST') + '/' \
                              + os.environ.get('DB_NAME')
                              
class Production(Config):
    """
    Production environment configurations
    """
    DEBUG = False
    TESTING = False
    SERVER_IP = '0.0.0.0'
    SQLALCHEMY_DATABASE_URI = 'postgresql://' \
                              + os.environ.get('DB_USERNAME') + ':' \
                              + os.environ.get('DB_PASSWORD') + '@' \
                              + os.environ.get('DB_HOST') + '/' \
                              + os.environ.get('DB_NAME')


if os.environ.get('FLASK_ENV') == 'production':
    EnvConfig = Production
else:
    EnvConfig = Development
