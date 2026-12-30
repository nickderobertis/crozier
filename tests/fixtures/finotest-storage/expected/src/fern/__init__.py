



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AuthorizedAgentSchema,
        AuthorizedAgentSchemaIdentity,
        BadRequest,
        BadRequestItem,
        ColombianIdentificationSchema,
        ColombianIdentificationSchemaDocumentType,
        CommercialSegmentSchema,
        CompanyIdSchema,
        CompanyState,
        GetAllCompaniesDtoSchema,
        IdSchema,
        MexicanIdentificationSchema,
        MexicanIdentificationSchemaDocumentType,
        NotFound,
        PaginationResponseSchema,
        UsaIdentificationSchema,
        UsaIdentificationSchemaDocumentType,
    )
    from .errors import BadRequestError, NotAcceptableError, NotFoundError, UnauthorizedError
    from . import commercial_segment, company
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "AuthorizedAgentSchema": ".types",
    "AuthorizedAgentSchemaIdentity": ".types",
    "BadRequest": ".types",
    "BadRequestError": ".errors",
    "BadRequestItem": ".types",
    "ColombianIdentificationSchema": ".types",
    "ColombianIdentificationSchemaDocumentType": ".types",
    "CommercialSegmentSchema": ".types",
    "CompanyIdSchema": ".types",
    "CompanyState": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetAllCompaniesDtoSchema": ".types",
    "IdSchema": ".types",
    "MexicanIdentificationSchema": ".types",
    "MexicanIdentificationSchemaDocumentType": ".types",
    "NotAcceptableError": ".errors",
    "NotFound": ".types",
    "NotFoundError": ".errors",
    "PaginationResponseSchema": ".types",
    "UnauthorizedError": ".errors",
    "UsaIdentificationSchema": ".types",
    "UsaIdentificationSchemaDocumentType": ".types",
    "__version__": ".version",
    "commercial_segment": ".commercial_segment",
    "company": ".company",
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
    "AsyncFernApi",
    "AuthorizedAgentSchema",
    "AuthorizedAgentSchemaIdentity",
    "BadRequest",
    "BadRequestError",
    "BadRequestItem",
    "ColombianIdentificationSchema",
    "ColombianIdentificationSchemaDocumentType",
    "CommercialSegmentSchema",
    "CompanyIdSchema",
    "CompanyState",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "GetAllCompaniesDtoSchema",
    "IdSchema",
    "MexicanIdentificationSchema",
    "MexicanIdentificationSchemaDocumentType",
    "NotAcceptableError",
    "NotFound",
    "NotFoundError",
    "PaginationResponseSchema",
    "UnauthorizedError",
    "UsaIdentificationSchema",
    "UsaIdentificationSchemaDocumentType",
    "__version__",
    "commercial_segment",
    "company",
]
