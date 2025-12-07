"""
Environment and application settings configuration.
"""
import os
from enum import Enum
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Environment(str, Enum):
    """Supported test environments."""
    PROD = "prod"
    LOCAL = "local"


class Settings:
    """Application settings based on environment."""
    
    def __init__(self):
        self.environment = os.getenv("ENVIRONMENT", Environment.LOCAL.value).lower()
        
        if self.environment == Environment.PROD.value:
            self.base_url = os.getenv("BASE_URL", "https://qa-portfolio-aleksei-47741cb36d62.herokuapp.com")
        else:  # LOCAL
            self.base_url = os.getenv("BASE_URL", "http://127.0.0.1:8000")
        
        # Override base_url if explicitly set
        if os.getenv("BASE_URL"):
            self.base_url = os.getenv("BASE_URL")
    
    @property
    def is_prod(self) -> bool:
        """Check if running in production environment."""
        return self.environment == Environment.PROD.value
    
    @property
    def is_local(self) -> bool:
        """Check if running in local environment."""
        return self.environment == Environment.LOCAL.value


# Global settings instance
settings = Settings()

# Export commonly used values
BASE_URL = settings.base_url
ENVIRONMENT = settings.environment

