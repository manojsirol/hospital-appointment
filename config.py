"""Configuration for Hospital App"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev_secret_hospital_app')
    DATABASE = 'hospital.db'
    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE = 'test.db'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
