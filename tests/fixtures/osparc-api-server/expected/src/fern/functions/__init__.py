



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse_ApplicationSchemaJson,
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse_ApplicationSchemaJson,
        GetFunctionV0FunctionsFunctionIdGetResponse,
        GetFunctionV0FunctionsFunctionIdGetResponse_Project,
        GetFunctionV0FunctionsFunctionIdGetResponse_PythonCode,
        GetFunctionV0FunctionsFunctionIdGetResponse_Solver,
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeIdOne,
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne,
        RegisterFunctionV0FunctionsPostRequest,
        RegisterFunctionV0FunctionsPostRequest_Project,
        RegisterFunctionV0FunctionsPostRequest_PythonCode,
        RegisterFunctionV0FunctionsPostRequest_Solver,
        RegisterFunctionV0FunctionsPostResponse,
        RegisterFunctionV0FunctionsPostResponse_Project,
        RegisterFunctionV0FunctionsPostResponse_PythonCode,
        RegisterFunctionV0FunctionsPostResponse_Solver,
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeIdOne,
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne,
        RunFunctionV0FunctionsFunctionIdRunPostResponse,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_Project,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_PythonCode,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_Solver,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Project,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_PythonCode,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Solver,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse": ".types",
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse_ApplicationSchemaJson": ".types",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse": ".types",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse_ApplicationSchemaJson": ".types",
    "GetFunctionV0FunctionsFunctionIdGetResponse": ".types",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Project": ".types",
    "GetFunctionV0FunctionsFunctionIdGetResponse_PythonCode": ".types",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Solver": ".types",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId": ".types",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeIdOne": ".types",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid": ".types",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne": ".types",
    "RegisterFunctionV0FunctionsPostRequest": ".types",
    "RegisterFunctionV0FunctionsPostRequest_Project": ".types",
    "RegisterFunctionV0FunctionsPostRequest_PythonCode": ".types",
    "RegisterFunctionV0FunctionsPostRequest_Solver": ".types",
    "RegisterFunctionV0FunctionsPostResponse": ".types",
    "RegisterFunctionV0FunctionsPostResponse_Project": ".types",
    "RegisterFunctionV0FunctionsPostResponse_PythonCode": ".types",
    "RegisterFunctionV0FunctionsPostResponse_Solver": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeIdOne": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Project": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_PythonCode": ".types",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Solver": ".types",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse": ".types",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project": ".types",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode": ".types",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver": ".types",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse": ".types",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Project": ".types",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_PythonCode": ".types",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Solver": ".types",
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
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse",
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse_ApplicationSchemaJson",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse_ApplicationSchemaJson",
    "GetFunctionV0FunctionsFunctionIdGetResponse",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Project",
    "GetFunctionV0FunctionsFunctionIdGetResponse_PythonCode",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Solver",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeIdOne",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne",
    "RegisterFunctionV0FunctionsPostRequest",
    "RegisterFunctionV0FunctionsPostRequest_Project",
    "RegisterFunctionV0FunctionsPostRequest_PythonCode",
    "RegisterFunctionV0FunctionsPostRequest_Solver",
    "RegisterFunctionV0FunctionsPostResponse",
    "RegisterFunctionV0FunctionsPostResponse_Project",
    "RegisterFunctionV0FunctionsPostResponse_PythonCode",
    "RegisterFunctionV0FunctionsPostResponse_Solver",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeIdOne",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Project",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_PythonCode",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Solver",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Project",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_PythonCode",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Solver",
]
