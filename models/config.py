from enum import Enum
import os
from typing import Optional

class ModelProvider(Enum):
    OPENAI = "openai"
    GEMINI = "gemini"
    OLLAMA = "ollama"

class ModelConfig:
    OPENAI_MODELS = ["gpt-3.5-turbo", "gpt-4"]
    GEMINI_MODELS = ["gemini-pro", "gemini-2.0-flash"]
    OLLAMA_MODELS = ["llama2", "mistral"]

    @staticmethod
    def get_active_providers() -> list[ModelProvider]:
        """Get list of active model providers from environment"""
        active_providers_str = os.getenv("ACTIVE_PROVIDERS", "openai,gemini")
        providers = []
        active_providers_list = [provider.strip().lower() for provider in active_providers_str.split(",")]
        if "ollama" not in active_providers_list:
            active_providers_list.append("ollama")
            active_providers_str = ",".join(active_providers_list)
        for provider in active_providers_str.split(","):
            try:
                providers.append(ModelProvider(provider.strip().lower()))
            except ValueError:
                continue
        return providers

    @staticmethod
    def get_model_name(provider: ModelProvider) -> Optional[str]:
        """Get model name for a specific provider from environment"""
        if provider == ModelProvider.OPENAI:
            model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
            if model in ModelConfig.OPENAI_MODELS:
                return model
        elif provider == ModelProvider.GEMINI:
            model = os.getenv("GEMINI_MODEL", "gemini-pro")
            if model in ModelConfig.GEMINI_MODELS:
                return model
        elif provider == ModelProvider.OLLAMA:
            model = os.getenv("OLLAMA_MODEL", "llama2")
            if model in ModelConfig.OLLAMA_MODELS:
                return model
        return None