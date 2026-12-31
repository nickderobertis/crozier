



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .create_agent import CreateAgent
    from .create_agent_metadata import CreateAgentMetadata
    from .create_app import CreateApp
    from .create_app_metadata import CreateAppMetadata
    from .create_run import CreateRun
    from .create_run_metadata import CreateRunMetadata
    from .create_user import CreateUser
    from .create_user_metadata import CreateUserMetadata
    from .delete_memories_input import DeleteMemoriesInput
    from .entity_input import EntityInput
    from .entity_input_entity_type import EntityInputEntityType
    from .exports_list_request_filters import ExportsListRequestFilters
    from .forbidden_error_body import ForbiddenErrorBody
    from .get_memory_input import GetMemoryInput
    from .memories_list_v2request_filters import MemoriesListV2RequestFilters
    from .not_found_error_body import NotFoundErrorBody
    from .update_memory_input import UpdateMemoryInput
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "CreateAgent": ".create_agent",
    "CreateAgentMetadata": ".create_agent_metadata",
    "CreateApp": ".create_app",
    "CreateAppMetadata": ".create_app_metadata",
    "CreateRun": ".create_run",
    "CreateRunMetadata": ".create_run_metadata",
    "CreateUser": ".create_user",
    "CreateUserMetadata": ".create_user_metadata",
    "DeleteMemoriesInput": ".delete_memories_input",
    "EntityInput": ".entity_input",
    "EntityInputEntityType": ".entity_input_entity_type",
    "ExportsListRequestFilters": ".exports_list_request_filters",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "GetMemoryInput": ".get_memory_input",
    "MemoriesListV2RequestFilters": ".memories_list_v2request_filters",
    "NotFoundErrorBody": ".not_found_error_body",
    "UpdateMemoryInput": ".update_memory_input",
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
    "BadRequestErrorBody",
    "CreateAgent",
    "CreateAgentMetadata",
    "CreateApp",
    "CreateAppMetadata",
    "CreateRun",
    "CreateRunMetadata",
    "CreateUser",
    "CreateUserMetadata",
    "DeleteMemoriesInput",
    "EntityInput",
    "EntityInputEntityType",
    "ExportsListRequestFilters",
    "ForbiddenErrorBody",
    "GetMemoryInput",
    "MemoriesListV2RequestFilters",
    "NotFoundErrorBody",
    "UpdateMemoryInput",
]
