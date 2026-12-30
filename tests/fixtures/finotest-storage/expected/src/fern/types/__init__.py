



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .authorized_agent_schema import AuthorizedAgentSchema
    from .authorized_agent_schema_identity import AuthorizedAgentSchemaIdentity
    from .bad_request import BadRequest
    from .bad_request_item import BadRequestItem
    from .colombian_identification_schema import ColombianIdentificationSchema
    from .colombian_identification_schema_document_type import ColombianIdentificationSchemaDocumentType
    from .commercial_segment_schema import CommercialSegmentSchema
    from .company_id_schema import CompanyIdSchema
    from .company_state import CompanyState
    from .get_all_companies_dto_schema import GetAllCompaniesDtoSchema
    from .id_schema import IdSchema
    from .mexican_identification_schema import MexicanIdentificationSchema
    from .mexican_identification_schema_document_type import MexicanIdentificationSchemaDocumentType
    from .not_found import NotFound
    from .pagination_response_schema import PaginationResponseSchema
    from .usa_identification_schema import UsaIdentificationSchema
    from .usa_identification_schema_document_type import UsaIdentificationSchemaDocumentType
_dynamic_imports: typing.Dict[str, str] = {
    "AuthorizedAgentSchema": ".authorized_agent_schema",
    "AuthorizedAgentSchemaIdentity": ".authorized_agent_schema_identity",
    "BadRequest": ".bad_request",
    "BadRequestItem": ".bad_request_item",
    "ColombianIdentificationSchema": ".colombian_identification_schema",
    "ColombianIdentificationSchemaDocumentType": ".colombian_identification_schema_document_type",
    "CommercialSegmentSchema": ".commercial_segment_schema",
    "CompanyIdSchema": ".company_id_schema",
    "CompanyState": ".company_state",
    "GetAllCompaniesDtoSchema": ".get_all_companies_dto_schema",
    "IdSchema": ".id_schema",
    "MexicanIdentificationSchema": ".mexican_identification_schema",
    "MexicanIdentificationSchemaDocumentType": ".mexican_identification_schema_document_type",
    "NotFound": ".not_found",
    "PaginationResponseSchema": ".pagination_response_schema",
    "UsaIdentificationSchema": ".usa_identification_schema",
    "UsaIdentificationSchemaDocumentType": ".usa_identification_schema_document_type",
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
    "AuthorizedAgentSchema",
    "AuthorizedAgentSchemaIdentity",
    "BadRequest",
    "BadRequestItem",
    "ColombianIdentificationSchema",
    "ColombianIdentificationSchemaDocumentType",
    "CommercialSegmentSchema",
    "CompanyIdSchema",
    "CompanyState",
    "GetAllCompaniesDtoSchema",
    "IdSchema",
    "MexicanIdentificationSchema",
    "MexicanIdentificationSchemaDocumentType",
    "NotFound",
    "PaginationResponseSchema",
    "UsaIdentificationSchema",
    "UsaIdentificationSchemaDocumentType",
]
