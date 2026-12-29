



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .benchmark_collection_type import BenchmarkCollectionType
    from .bookmark_arguments import BookmarkArguments
    from .chat_record import ChatRecord
    from .cookbook_response_model import CookbookResponseModel
    from .dataset_response_dto import DatasetResponseDto
    from .endpoint_data_model import EndpointDataModel
    from .http_validation_error import HttpValidationError
    from .prompt_info import PromptInfo
    from .prompt_template import PromptTemplate
    from .recipe_response_model import RecipeResponseModel
    from .root_model_list_prompt_template import RootModelListPromptTemplate
    from .root_model_prompt_info import RootModelPromptInfo
    from .session_metadata_model import SessionMetadataModel
    from .session_response_model import SessionResponseModel
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "BenchmarkCollectionType": ".benchmark_collection_type",
    "BookmarkArguments": ".bookmark_arguments",
    "ChatRecord": ".chat_record",
    "CookbookResponseModel": ".cookbook_response_model",
    "DatasetResponseDto": ".dataset_response_dto",
    "EndpointDataModel": ".endpoint_data_model",
    "HttpValidationError": ".http_validation_error",
    "PromptInfo": ".prompt_info",
    "PromptTemplate": ".prompt_template",
    "RecipeResponseModel": ".recipe_response_model",
    "RootModelListPromptTemplate": ".root_model_list_prompt_template",
    "RootModelPromptInfo": ".root_model_prompt_info",
    "SessionMetadataModel": ".session_metadata_model",
    "SessionResponseModel": ".session_response_model",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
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
    "BenchmarkCollectionType",
    "BookmarkArguments",
    "ChatRecord",
    "CookbookResponseModel",
    "DatasetResponseDto",
    "EndpointDataModel",
    "HttpValidationError",
    "PromptInfo",
    "PromptTemplate",
    "RecipeResponseModel",
    "RootModelListPromptTemplate",
    "RootModelPromptInfo",
    "SessionMetadataModel",
    "SessionResponseModel",
    "ValidationError",
    "ValidationErrorLocItem",
]
