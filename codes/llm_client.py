"""
Unified LLM Client Factory

Supports multiple LLM backends:
- OpenAI API (o3-mini, GPT-4, etc.)
- vLLM (local inference with DeepSeek, Qwen, etc.)
- HuggingFace Inference API (via InferenceClient)
"""

import os
import json
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional


class BaseLLMClient(ABC):
    """Abstract base class for LLM clients."""

    @abstractmethod
    def create_completion(self, messages: List[Dict[str, str]], **kwargs) -> Any:
        """Create a chat completion."""
        pass

    @abstractmethod
    def get_completion_text(self, completion: Any) -> str:
        """Extract text from completion response."""
        pass

    @abstractmethod
    def get_completion_json(self, completion: Any) -> Dict:
        """Convert completion to JSON format for cost tracking."""
        pass


class OpenAIClient(BaseLLMClient):
    """OpenAI API client wrapper."""

    def __init__(self, api_key: str, model: str = "o3-mini"):
        from openai import OpenAI
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def create_completion(self, messages: List[Dict[str, str]], **kwargs) -> Any:
        """Create OpenAI chat completion."""
        model = kwargs.get('model', self.model)

        # Handle o3-mini special case with reasoning_effort
        if "o3-mini" in model:
            return self.client.chat.completions.create(
                model=model,
                reasoning_effort="high",
                messages=messages
            )
        else:
            return self.client.chat.completions.create(
                model=model,
                messages=messages
            )

    def get_completion_text(self, completion: Any) -> str:
        """Extract text from OpenAI completion."""
        return completion.choices[0].message.content

    def get_completion_json(self, completion: Any) -> Dict:
        """Convert OpenAI completion to JSON."""
        return json.loads(completion.model_dump_json())


class VLLMClient(BaseLLMClient):
    """vLLM local inference client wrapper."""

    def __init__(self, model_name: str, tp_size: int = 2,
                 max_model_len: int = 128000, temperature: float = 1.0):
        from transformers import AutoTokenizer
        from vllm import LLM, SamplingParams

        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)

        # Model-specific configurations
        if "Qwen" in model_name:
            self.llm = LLM(
                model=model_name,
                tensor_parallel_size=tp_size,
                max_model_len=max_model_len,
                gpu_memory_utilization=0.95,
                trust_remote_code=True,
                enforce_eager=True,
                rope_scaling={
                    "factor": 4.0,
                    "original_max_position_embeddings": 32768,
                    "type": "yarn"
                }
            )
            self.sampling_params = SamplingParams(
                temperature=temperature,
                max_tokens=131072
            )

        elif "deepseek" in model_name:
            self.llm = LLM(
                model=model_name,
                tensor_parallel_size=tp_size,
                max_model_len=max_model_len,
                gpu_memory_utilization=0.95,
                trust_remote_code=True,
                enforce_eager=True
            )
            self.sampling_params = SamplingParams(
                temperature=temperature,
                max_tokens=128000,
                stop_token_ids=[self.tokenizer.eos_token_id]
            )
        else:
            # Default configuration
            self.llm = LLM(
                model=model_name,
                tensor_parallel_size=tp_size,
                max_model_len=max_model_len,
                gpu_memory_utilization=0.95
            )
            self.sampling_params = SamplingParams(
                temperature=temperature,
                max_tokens=max_model_len
            )

    def create_completion(self, messages: List[Dict[str, str]], **kwargs) -> Any:
        """Create vLLM completion."""
        prompt_token_ids = [
            self.tokenizer.apply_chat_template(
                messages,
                add_generation_prompt=True
            )
        ]

        outputs = self.llm.generate(
            prompt_token_ids=prompt_token_ids,
            sampling_params=self.sampling_params
        )

        return outputs[0].outputs[0].text

    def get_completion_text(self, completion: Any) -> str:
        """Extract text from vLLM completion."""
        # vLLM returns text directly
        return completion

    def get_completion_json(self, completion: Any) -> Dict:
        """Convert vLLM completion to JSON format."""
        return {'text': completion}


class HuggingFaceClient(BaseLLMClient):
    """HuggingFace Inference API client wrapper."""

    def __init__(self, api_key: str, model: str, provider: str = "featherless-ai",
                 temperature: float = 0.1, top_p: float = 0.8, stream: bool = False):
        from huggingface_hub import InferenceClient

        self.client = InferenceClient(
            provider=provider,
            api_key=api_key
        )
        self.model = model
        self.temperature = temperature
        self.top_p = top_p
        self.stream = stream

    def create_completion(self, messages: List[Dict[str, str]], **kwargs) -> Any:
        """Create HuggingFace completion."""
        model = kwargs.get('model', self.model)
        temperature = kwargs.get('temperature', self.temperature)
        top_p = kwargs.get('top_p', self.top_p)
        stream = kwargs.get('stream', self.stream)

        if stream:
            # Return streaming response
            return self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                top_p=top_p,
                stream=True
            )
        else:
            # Non-streaming response
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                top_p=top_p,
                stream=False
            )
            return response

    def get_completion_text(self, completion: Any) -> str:
        """Extract text from HuggingFace completion."""
        if self.stream:
            # Collect streaming chunks
            text = ""
            for chunk in completion:
                if chunk.choices[0].delta.content:
                    text += chunk.choices[0].delta.content
            return text
        else:
            # Non-streaming response
            return completion.choices[0].message.content

    def get_completion_json(self, completion: Any) -> Dict:
        """Convert HuggingFace completion to JSON format."""
        if self.stream:
            # For streaming, we already collected the text
            return {'text': self.get_completion_text(completion)}
        else:
            # Convert to dict-like structure
            return {
                'text': completion.choices[0].message.content,
                'model': self.model,
                'finish_reason': completion.choices[0].finish_reason
            }


def create_llm_client(
    provider: str = "openai",
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    **kwargs
) -> BaseLLMClient:
    """
    Factory function to create appropriate LLM client.

    Args:
        provider: One of "openai", "vllm", or "huggingface"
        api_key: API key (for OpenAI/HuggingFace)
        model: Model name/identifier
        **kwargs: Additional provider-specific arguments

    Returns:
        Configured LLM client instance

    Examples:
        # OpenAI
        client = create_llm_client("openai", api_key=os.environ["OPENAI_API_KEY"], model="o3-mini")

        # vLLM
        client = create_llm_client("vllm", model="deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct", tp_size=2)

        # HuggingFace
        client = create_llm_client("huggingface", api_key=os.environ["HF_TOKEN"],
                                   model="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full")
    """
    provider = provider.lower()

    if provider == "openai":
        if api_key is None:
            api_key = os.environ.get("OPENAI_API_KEY")
        if model is None:
            model = "o3-mini"
        return OpenAIClient(api_key=api_key, model=model)

    elif provider == "vllm":
        if model is None:
            model = "deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct"
        return VLLMClient(
            model_name=model,
            tp_size=kwargs.get('tp_size', 2),
            max_model_len=kwargs.get('max_model_len', 128000),
            temperature=kwargs.get('temperature', 1.0)
        )

    elif provider == "huggingface":
        if api_key is None:
            api_key = os.environ.get("HF_TOKEN")
        if model is None:
            model = "Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
        return HuggingFaceClient(
            api_key=api_key,
            model=model,
            provider=kwargs.get('hf_provider', 'featherless-ai'),
            temperature=kwargs.get('temperature', 0.1),
            top_p=kwargs.get('top_p', 0.8),
            stream=kwargs.get('stream', False)
        )

    else:
        raise ValueError(f"Unknown provider: {provider}. Choose from 'openai', 'vllm', or 'huggingface'")
