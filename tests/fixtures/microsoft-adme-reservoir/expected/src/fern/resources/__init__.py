



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        DataArrayReadApiGetArrayMetaDataResponse,
        DataArrayReadApiGetArrayMetaDataResponseArrayType,
        DataArrayReadApiGetArrayMetaDataResponseUid,
        DataArrayReadApiGetArrayRequestFormat,
        DataArrayReadApiGetArrayResponse,
        DataArrayReadApiGetArrayResponseData,
        DataArrayReadApiGetArrayResponseUid,
        DataArrayReadApiGetObjectArraysResponseItem,
        DataArrayReadApiGetObjectArraysResponseItemArrayType,
        DataArrayReadApiGetObjectArraysResponseItemUid,
        ObjectsReadApiGetDataObjectRequestFormat,
        ObjectsReadApiGetDataObjectResponseItem,
        ObjectsReadApiGetDataObjectResponseItemCitation,
        ResourcesReadApiGraphResourcesResponseItem,
        ResourcesReadApiGraphResourcesResponseItemActiveStatus,
        ResourcesReadApiGraphSourcesResponseItem,
        ResourcesReadApiGraphSourcesResponseItemActiveStatus,
        ResourcesReadApiGraphTargetsResponseItem,
        ResourcesReadApiGraphTargetsResponseItemActiveStatus,
        ResourcesReadApiListDataspacesResponseItem,
        ResourcesReadApiListResourcesByTypesResponseItem,
        ResourcesReadApiListResourcesByTypesResponseItemActiveStatus,
        ResourcesReadApiListResourcesResponseItem,
        ResourcesReadApiListResourcesResponseItemActiveStatus,
        ResourcesReadApiListSourcesResponseItem,
        ResourcesReadApiListSourcesResponseItemActiveStatus,
        ResourcesReadApiListTargetsResponseItem,
        ResourcesReadApiListTargetsResponseItemActiveStatus,
        ResourcesReadApiListTypesResponseItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DataArrayReadApiGetArrayMetaDataResponse": ".types",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType": ".types",
    "DataArrayReadApiGetArrayMetaDataResponseUid": ".types",
    "DataArrayReadApiGetArrayRequestFormat": ".types",
    "DataArrayReadApiGetArrayResponse": ".types",
    "DataArrayReadApiGetArrayResponseData": ".types",
    "DataArrayReadApiGetArrayResponseUid": ".types",
    "DataArrayReadApiGetObjectArraysResponseItem": ".types",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType": ".types",
    "DataArrayReadApiGetObjectArraysResponseItemUid": ".types",
    "ObjectsReadApiGetDataObjectRequestFormat": ".types",
    "ObjectsReadApiGetDataObjectResponseItem": ".types",
    "ObjectsReadApiGetDataObjectResponseItemCitation": ".types",
    "ResourcesReadApiGraphResourcesResponseItem": ".types",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus": ".types",
    "ResourcesReadApiGraphSourcesResponseItem": ".types",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus": ".types",
    "ResourcesReadApiGraphTargetsResponseItem": ".types",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus": ".types",
    "ResourcesReadApiListDataspacesResponseItem": ".types",
    "ResourcesReadApiListResourcesByTypesResponseItem": ".types",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus": ".types",
    "ResourcesReadApiListResourcesResponseItem": ".types",
    "ResourcesReadApiListResourcesResponseItemActiveStatus": ".types",
    "ResourcesReadApiListSourcesResponseItem": ".types",
    "ResourcesReadApiListSourcesResponseItemActiveStatus": ".types",
    "ResourcesReadApiListTargetsResponseItem": ".types",
    "ResourcesReadApiListTargetsResponseItemActiveStatus": ".types",
    "ResourcesReadApiListTypesResponseItem": ".types",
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
    "DataArrayReadApiGetArrayMetaDataResponse",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType",
    "DataArrayReadApiGetArrayMetaDataResponseUid",
    "DataArrayReadApiGetArrayRequestFormat",
    "DataArrayReadApiGetArrayResponse",
    "DataArrayReadApiGetArrayResponseData",
    "DataArrayReadApiGetArrayResponseUid",
    "DataArrayReadApiGetObjectArraysResponseItem",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType",
    "DataArrayReadApiGetObjectArraysResponseItemUid",
    "ObjectsReadApiGetDataObjectRequestFormat",
    "ObjectsReadApiGetDataObjectResponseItem",
    "ObjectsReadApiGetDataObjectResponseItemCitation",
    "ResourcesReadApiGraphResourcesResponseItem",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphSourcesResponseItem",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphTargetsResponseItem",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus",
    "ResourcesReadApiListDataspacesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus",
    "ResourcesReadApiListResourcesResponseItem",
    "ResourcesReadApiListResourcesResponseItemActiveStatus",
    "ResourcesReadApiListSourcesResponseItem",
    "ResourcesReadApiListSourcesResponseItemActiveStatus",
    "ResourcesReadApiListTargetsResponseItem",
    "ResourcesReadApiListTargetsResponseItemActiveStatus",
    "ResourcesReadApiListTypesResponseItem",
]
