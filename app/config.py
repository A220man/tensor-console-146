"""
Configuration for tensor-console-146 LLM inference server.

Reads from environment variables with sensible defaults.
"""

import os
from typing import Optional

# Server settings
HOST: str = os.getenv("TENSOR_CONSOLE_HOST", "127.0.0.1")
PORT: int = int(os.getenv("TENSOR_CONSOLE_PORT", "8000"))
DEBUG: bool = os.getenv("TENSOR_CONSOLE_DEBUG", "0") == "1"

# Model settings
DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "")
MAX_CONTEXT_LENGTH: int = int(os.getenv("MAX_CONTEXT_LENGTH", "262144"))

# Memory guard settings
MEMORY_GUARD_TIER: str = os.getenv("MEMORY_GUARD_TIER", "balanced")
WIRED_LIMIT_MB: Optional[int] = None
if os.getenv("IOGPU_WIRED_LIMIT_MB"):
    WIRED_LIMIT_MB = int(os.getenv("IOGPU_WIRED_LIMIT_MB"))

# Caching settings
ENABLE_SSD_CACHE: bool = os.getenv("OMLX_CACHE_ENABLED", "1") == "1"
CACHE_BLOCK_SIZE: int = int(os.getenv("CACHE_BLOCK_SIZE", "256"))

# MTP settings
MTP_ENABLED: bool = os.getenv("MTP_ENABLED", "1") == "1"
MTP_FIXED_DEPTH: Optional[int] = None
if os.getenv("MTP_FIXED_DEPTH"):
    MTP_FIXED_DEPTH = int(os.getenv("MTP_FIXED_DEPTH"))

# DSML settings
DSML_ENABLED: bool = os.getenv("DSML_ENABLED", "1") == "1"

# Thinking settings
THINKING_ENABLED: bool = os.getenv("THINKING_ENABLED", "0") == "1"


class Settings:
    """Settings container loaded at startup."""
    
    def __init__(self):
        self.host = HOST
        self.port = PORT
        self.debug = DEBUG
        self.default_model = DEFAULT_MODEL
        self.max_context_length = MAX_CONTEXT_LENGTH
        self.memory_guard_tier = MEMORY_GUARD_TIER
        self.wired_limit_mb = WIRED_LIMIT_MB
        self.enable_ssd_cache = ENABLE_SSD_CACHE
        self.cache_block_size = CACHE_BLOCK_SIZE
        self.mtp_enabled = MTP_ENABLED
        self.mtp_fixed_depth = MTP_FIXED_DEPTH
        self.dsml_enabled = DSML_ENABLED
        self.thinking_enabled = THINKING_ENABLED


# Singleton instance
settings = Settings()

# Export for easy access
__all__ = ["settings", "HOST", "PORT", "DEBUG", "DEFAULT_MODEL", "MAX_CONTEXT_LENGTH",
           "MEMORY_GUARD_TIER", "WIRED_LIMIT_MB", "ENABLE_SSD_CACHE", "CACHE_BLOCK_SIZE",
           "MTP_ENABLED", "MTP_FIXED_DEPTH", "DSML_ENABLED", "THINKING_ENABLED"]
