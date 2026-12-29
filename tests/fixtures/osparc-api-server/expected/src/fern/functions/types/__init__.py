



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_function_inputschema_v0functions_function_id_input_schema_get_response import (
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse_ApplicationSchemaJson,
    )
    from .get_function_outputschema_v0functions_function_id_output_schema_get_response import (
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse_ApplicationSchemaJson,
    )
    from .get_function_v0functions_function_id_get_response import (
        GetFunctionV0FunctionsFunctionIdGetResponse,
        GetFunctionV0FunctionsFunctionIdGetResponse_Project,
        GetFunctionV0FunctionsFunctionIdGetResponse_PythonCode,
        GetFunctionV0FunctionsFunctionIdGetResponse_Solver,
    )
    from .map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id import (
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
    )
    from .map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id_one import (
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeIdOne,
    )
    from .map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid import (
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
    )
    from .map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid_one import (
        MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne,
    )
    from .register_function_v0functions_post_request import (
        RegisterFunctionV0FunctionsPostRequest,
        RegisterFunctionV0FunctionsPostRequest_Project,
        RegisterFunctionV0FunctionsPostRequest_PythonCode,
        RegisterFunctionV0FunctionsPostRequest_Solver,
    )
    from .register_function_v0functions_post_response import (
        RegisterFunctionV0FunctionsPostResponse,
        RegisterFunctionV0FunctionsPostResponse_Project,
        RegisterFunctionV0FunctionsPostResponse_PythonCode,
        RegisterFunctionV0FunctionsPostResponse_Solver,
    )
    from .run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id import (
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
    )
    from .run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id_one import (
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeIdOne,
    )
    from .run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid import (
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
    )
    from .run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid_one import (
        RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne,
    )
    from .run_function_v0functions_function_id_run_post_response import (
        RunFunctionV0FunctionsFunctionIdRunPostResponse,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_Project,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_PythonCode,
        RunFunctionV0FunctionsFunctionIdRunPostResponse_Solver,
    )
    from .update_function_description_v0functions_function_id_description_patch_response import (
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver,
    )
    from .update_function_title_v0functions_function_id_title_patch_response import (
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Project,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_PythonCode,
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Solver,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse": ".get_function_inputschema_v0functions_function_id_input_schema_get_response",
    "GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse_ApplicationSchemaJson": ".get_function_inputschema_v0functions_function_id_input_schema_get_response",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse": ".get_function_outputschema_v0functions_function_id_output_schema_get_response",
    "GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse_ApplicationSchemaJson": ".get_function_outputschema_v0functions_function_id_output_schema_get_response",
    "GetFunctionV0FunctionsFunctionIdGetResponse": ".get_function_v0functions_function_id_get_response",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Project": ".get_function_v0functions_function_id_get_response",
    "GetFunctionV0FunctionsFunctionIdGetResponse_PythonCode": ".get_function_v0functions_function_id_get_response",
    "GetFunctionV0FunctionsFunctionIdGetResponse_Solver": ".get_function_v0functions_function_id_get_response",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId": ".map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeIdOne": ".map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id_one",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid": ".map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid",
    "MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne": ".map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid_one",
    "RegisterFunctionV0FunctionsPostRequest": ".register_function_v0functions_post_request",
    "RegisterFunctionV0FunctionsPostRequest_Project": ".register_function_v0functions_post_request",
    "RegisterFunctionV0FunctionsPostRequest_PythonCode": ".register_function_v0functions_post_request",
    "RegisterFunctionV0FunctionsPostRequest_Solver": ".register_function_v0functions_post_request",
    "RegisterFunctionV0FunctionsPostResponse": ".register_function_v0functions_post_response",
    "RegisterFunctionV0FunctionsPostResponse_Project": ".register_function_v0functions_post_response",
    "RegisterFunctionV0FunctionsPostResponse_PythonCode": ".register_function_v0functions_post_response",
    "RegisterFunctionV0FunctionsPostResponse_Solver": ".register_function_v0functions_post_response",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId": ".run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeIdOne": ".run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id_one",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid": ".run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid",
    "RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne": ".run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid_one",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse": ".run_function_v0functions_function_id_run_post_response",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Project": ".run_function_v0functions_function_id_run_post_response",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_PythonCode": ".run_function_v0functions_function_id_run_post_response",
    "RunFunctionV0FunctionsFunctionIdRunPostResponse_Solver": ".run_function_v0functions_function_id_run_post_response",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse": ".update_function_description_v0functions_function_id_description_patch_response",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project": ".update_function_description_v0functions_function_id_description_patch_response",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode": ".update_function_description_v0functions_function_id_description_patch_response",
    "UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver": ".update_function_description_v0functions_function_id_description_patch_response",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse": ".update_function_title_v0functions_function_id_title_patch_response",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Project": ".update_function_title_v0functions_function_id_title_patch_response",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_PythonCode": ".update_function_title_v0functions_function_id_title_patch_response",
    "UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse_Solver": ".update_function_title_v0functions_function_id_title_patch_response",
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
