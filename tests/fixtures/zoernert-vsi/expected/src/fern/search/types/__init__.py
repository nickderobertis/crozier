



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_collections_collection_id_snippets_chunk_id_response import (
        GetCollectionsCollectionIdSnippetsChunkIdResponse,
    )
    from .get_collections_collection_id_snippets_chunk_id_response_data import (
        GetCollectionsCollectionIdSnippetsChunkIdResponseData,
    )
    from .get_search_documents_id_response import GetSearchDocumentsIdResponse
    from .get_search_documents_id_response_data import GetSearchDocumentsIdResponseData
    from .get_search_documents_id_similar_response import GetSearchDocumentsIdSimilarResponse
    from .get_search_documents_id_similar_response_data import GetSearchDocumentsIdSimilarResponseData
    from .get_search_response import GetSearchResponse
    from .get_search_response_data import GetSearchResponseData
    from .post_collections_id_ask_response import PostCollectionsIdAskResponse
    from .post_collections_id_search_response import PostCollectionsIdSearchResponse
    from .post_collections_id_search_response_data import PostCollectionsIdSearchResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "GetCollectionsCollectionIdSnippetsChunkIdResponse": ".get_collections_collection_id_snippets_chunk_id_response",
    "GetCollectionsCollectionIdSnippetsChunkIdResponseData": ".get_collections_collection_id_snippets_chunk_id_response_data",
    "GetSearchDocumentsIdResponse": ".get_search_documents_id_response",
    "GetSearchDocumentsIdResponseData": ".get_search_documents_id_response_data",
    "GetSearchDocumentsIdSimilarResponse": ".get_search_documents_id_similar_response",
    "GetSearchDocumentsIdSimilarResponseData": ".get_search_documents_id_similar_response_data",
    "GetSearchResponse": ".get_search_response",
    "GetSearchResponseData": ".get_search_response_data",
    "PostCollectionsIdAskResponse": ".post_collections_id_ask_response",
    "PostCollectionsIdSearchResponse": ".post_collections_id_search_response",
    "PostCollectionsIdSearchResponseData": ".post_collections_id_search_response_data",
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
    "GetCollectionsCollectionIdSnippetsChunkIdResponse",
    "GetCollectionsCollectionIdSnippetsChunkIdResponseData",
    "GetSearchDocumentsIdResponse",
    "GetSearchDocumentsIdResponseData",
    "GetSearchDocumentsIdSimilarResponse",
    "GetSearchDocumentsIdSimilarResponseData",
    "GetSearchResponse",
    "GetSearchResponseData",
    "PostCollectionsIdAskResponse",
    "PostCollectionsIdSearchResponse",
    "PostCollectionsIdSearchResponseData",
]
