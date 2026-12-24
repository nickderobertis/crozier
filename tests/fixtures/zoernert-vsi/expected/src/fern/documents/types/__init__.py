



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_collections_collection_id_documents_document_id_response import (
        DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
    )
    from .get_collections_id_documents_response import GetCollectionsIdDocumentsResponse
    from .get_collections_id_documents_response_pagination import GetCollectionsIdDocumentsResponsePagination
    from .post_collections_id_documents_create_text_request_type import PostCollectionsIdDocumentsCreateTextRequestType
    from .post_collections_id_documents_create_text_response import PostCollectionsIdDocumentsCreateTextResponse
    from .post_collections_id_documents_create_text_response_processing_method import (
        PostCollectionsIdDocumentsCreateTextResponseProcessingMethod,
    )
    from .post_upload_collection_id_response import PostUploadCollectionIdResponse
    from .post_upload_collection_id_response_document import PostUploadCollectionIdResponseDocument
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteCollectionsCollectionIdDocumentsDocumentIdResponse": ".delete_collections_collection_id_documents_document_id_response",
    "GetCollectionsIdDocumentsResponse": ".get_collections_id_documents_response",
    "GetCollectionsIdDocumentsResponsePagination": ".get_collections_id_documents_response_pagination",
    "PostCollectionsIdDocumentsCreateTextRequestType": ".post_collections_id_documents_create_text_request_type",
    "PostCollectionsIdDocumentsCreateTextResponse": ".post_collections_id_documents_create_text_response",
    "PostCollectionsIdDocumentsCreateTextResponseProcessingMethod": ".post_collections_id_documents_create_text_response_processing_method",
    "PostUploadCollectionIdResponse": ".post_upload_collection_id_response",
    "PostUploadCollectionIdResponseDocument": ".post_upload_collection_id_response_document",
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
    "DeleteCollectionsCollectionIdDocumentsDocumentIdResponse",
    "GetCollectionsIdDocumentsResponse",
    "GetCollectionsIdDocumentsResponsePagination",
    "PostCollectionsIdDocumentsCreateTextRequestType",
    "PostCollectionsIdDocumentsCreateTextResponse",
    "PostCollectionsIdDocumentsCreateTextResponseProcessingMethod",
    "PostUploadCollectionIdResponse",
    "PostUploadCollectionIdResponseDocument",
]
