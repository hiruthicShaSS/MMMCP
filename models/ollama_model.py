import ollama
import os
import logging
from .config import ModelConfig, ModelProvider

logger = logging.getLogger(__name__)

class OllamaModel:
    def __init__(self, model_name: str = None):
        if not model_name:
            self.model_name = ModelConfig.get_model_name(ModelProvider.OLLAMA)
            if not self.model_name:
                raise ValueError("Invalid Ollama model specified in environment")
        else:
            self.model_name = model_name

        self.client = ollama
        logger.debug(f"Ollama client initialized with model {self.model_name}")

    async def generate(self, prompt: str) -> str:
        """Generate text using Ollama"""
        try:
            logger.debug(f"Calling Ollama API with model {self.model_name}")
            logger.info("Using Ollama model to generate text")
            response = await self.client.generate(model=self.model_name, prompt=prompt)
            text = response['response']
            logger.debug("Ollama response received")
            return text
        except Exception as e:
            logger.error(f"Ollama API error: {str(e)}", exc_info=True)
            return f"Error: {str(e)}"