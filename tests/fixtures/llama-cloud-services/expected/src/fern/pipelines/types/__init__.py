



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .list_pipeline_documents_api_v1pipelines_pipeline_id_documents_get_request_status_refresh_policy import (
        ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy,
    )
    from .paginated_list_pipeline_documents_api_v1pipelines_pipeline_id_documents_paginated_get_request_status_refresh_policy import (
        PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy,
    )
    from .pipeline_update_embedding_config import (
        PipelineUpdateEmbeddingConfig,
        PipelineUpdateEmbeddingConfig_AzureEmbedding,
        PipelineUpdateEmbeddingConfig_BedrockEmbedding,
        PipelineUpdateEmbeddingConfig_CohereEmbedding,
        PipelineUpdateEmbeddingConfig_GeminiEmbedding,
        PipelineUpdateEmbeddingConfig_HuggingfaceApiEmbedding,
        PipelineUpdateEmbeddingConfig_OpenaiEmbedding,
        PipelineUpdateEmbeddingConfig_VertexaiEmbedding,
    )
    from .pipeline_update_transform_config import PipelineUpdateTransformConfig
    from .retrieval_params_search_filters_inference_schema_value import RetrievalParamsSearchFiltersInferenceSchemaValue
_dynamic_imports: typing.Dict[str, str] = {
    "ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy": ".list_pipeline_documents_api_v1pipelines_pipeline_id_documents_get_request_status_refresh_policy",
    "PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy": ".paginated_list_pipeline_documents_api_v1pipelines_pipeline_id_documents_paginated_get_request_status_refresh_policy",
    "PipelineUpdateEmbeddingConfig": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_AzureEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_BedrockEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_CohereEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_GeminiEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_HuggingfaceApiEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_OpenaiEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateEmbeddingConfig_VertexaiEmbedding": ".pipeline_update_embedding_config",
    "PipelineUpdateTransformConfig": ".pipeline_update_transform_config",
    "RetrievalParamsSearchFiltersInferenceSchemaValue": ".retrieval_params_search_filters_inference_schema_value",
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
    "ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy",
    "PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy",
    "PipelineUpdateEmbeddingConfig",
    "PipelineUpdateEmbeddingConfig_AzureEmbedding",
    "PipelineUpdateEmbeddingConfig_BedrockEmbedding",
    "PipelineUpdateEmbeddingConfig_CohereEmbedding",
    "PipelineUpdateEmbeddingConfig_GeminiEmbedding",
    "PipelineUpdateEmbeddingConfig_HuggingfaceApiEmbedding",
    "PipelineUpdateEmbeddingConfig_OpenaiEmbedding",
    "PipelineUpdateEmbeddingConfig_VertexaiEmbedding",
    "PipelineUpdateTransformConfig",
    "RetrievalParamsSearchFiltersInferenceSchemaValue",
]
