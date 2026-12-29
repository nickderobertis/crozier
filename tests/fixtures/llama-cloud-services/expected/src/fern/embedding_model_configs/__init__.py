



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        EmbeddingModelConfigCreateEmbeddingConfig,
        EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_BedrockEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_CohereEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_GeminiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_HuggingfaceApiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_OpenaiEmbedding,
        EmbeddingModelConfigCreateEmbeddingConfig_VertexaiEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig,
        EmbeddingModelConfigUpdateEmbeddingConfig_AzureEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_BedrockEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_CohereEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_GeminiEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_HuggingfaceApiEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_OpenaiEmbedding,
        EmbeddingModelConfigUpdateEmbeddingConfig_VertexaiEmbedding,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "EmbeddingModelConfigCreateEmbeddingConfig": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_BedrockEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_CohereEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_GeminiEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_HuggingfaceApiEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_OpenaiEmbedding": ".types",
    "EmbeddingModelConfigCreateEmbeddingConfig_VertexaiEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_AzureEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_BedrockEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_CohereEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_GeminiEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_HuggingfaceApiEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_OpenaiEmbedding": ".types",
    "EmbeddingModelConfigUpdateEmbeddingConfig_VertexaiEmbedding": ".types",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "EmbeddingModelConfigCreateEmbeddingConfig",
    "EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_BedrockEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_CohereEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_GeminiEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_HuggingfaceApiEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_OpenaiEmbedding",
    "EmbeddingModelConfigCreateEmbeddingConfig_VertexaiEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig",
    "EmbeddingModelConfigUpdateEmbeddingConfig_AzureEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_BedrockEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_CohereEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_GeminiEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_HuggingfaceApiEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_OpenaiEmbedding",
    "EmbeddingModelConfigUpdateEmbeddingConfig_VertexaiEmbedding",
]
