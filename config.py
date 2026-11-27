import os

basedir = os.path.abspath(os.path.dirname(__file__))

class BaseConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'noise-ecommerce-unified-secret-2026')
    SESSION_COOKIE_NAME = 'noise_session'
    SESSION_COOKIE_SAMESITE = 'Lax'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Ranking Engine Integration
    # Use 127.0.0.1 (not 'localhost'): on Windows 'localhost' resolves to ::1 first,
    # and the engine listens on IPv4, costing ~2s per call before the fallback.
    RANKING_ENGINE_URL = os.environ.get('RANKING_ENGINE_URL', 'http://127.0.0.1:5000')
    RANKING_COMPANY_ID = int(os.environ.get('RANKING_COMPANY_ID', '1'))
    # Shared secret sent as X-API-Key when writing products to the engine.
    ENGINE_API_KEY = os.environ.get('ENGINE_API_KEY', 'noise-engine-shared-key-2026')
    
    # Storefront settings
    PORT = int(os.environ.get('PORT', '5001'))
    CURRENCY_SYMBOL = "₹"
    FREE_SHIPPING_THRESHOLD = 999.0
    SHIPPING_FEE = 99.0
    GST_PERCENT = 18.0

class DevelopmentConfig(BaseConfig):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'noise_ecommerce.db')

class TestingConfig(BaseConfig):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('TEST_DATABASE_URL') or 'sqlite:///:memory:'
    RANKING_ENGINE_URL = os.environ.get('RANKING_ENGINE_URL', 'http://127.0.0.1:5000')
    RANKING_COMPANY_ID = int(os.environ.get('RANKING_COMPANY_ID', '1'))

class ProductionConfig(BaseConfig):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'noise_ecommerce.db')

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
