



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_assistant_request_model import CreateAssistantRequestModel
    from .create_assistant_request_response_format import CreateAssistantRequestResponseFormat
    from .create_assistant_request_response_format_zero import CreateAssistantRequestResponseFormatZero
    from .create_assistant_request_tool_resources import CreateAssistantRequestToolResources
    from .create_assistant_request_tool_resources_code_interpreter import (
        CreateAssistantRequestToolResourcesCodeInterpreter,
    )
    from .create_assistant_request_tool_resources_file_search import CreateAssistantRequestToolResourcesFileSearch
    from .create_assistant_request_tool_resources_file_search_vector_stores_item import (
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItem,
    )
    from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy import (
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy,
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto,
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static,
    )
    from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_auto import (
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto,
    )
    from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static import (
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic,
    )
    from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static_static import (
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic,
    )
    from .create_assistant_request_tools_item import (
        CreateAssistantRequestToolsItem,
        CreateAssistantRequestToolsItem_CodeInterpreter,
        CreateAssistantRequestToolsItem_FileSearch,
        CreateAssistantRequestToolsItem_Function,
    )
    from .create_run_request_include_item import CreateRunRequestIncludeItem
    from .create_run_request_model import CreateRunRequestModel
    from .create_run_request_response_format import CreateRunRequestResponseFormat
    from .create_run_request_response_format_zero import CreateRunRequestResponseFormatZero
    from .create_run_request_tool_choice import CreateRunRequestToolChoice
    from .create_run_request_tool_choice_zero import CreateRunRequestToolChoiceZero
    from .create_run_request_tools_item import (
        CreateRunRequestToolsItem,
        CreateRunRequestToolsItem_CodeInterpreter,
        CreateRunRequestToolsItem_FileSearch,
        CreateRunRequestToolsItem_Function,
    )
    from .create_run_request_truncation_strategy import CreateRunRequestTruncationStrategy
    from .create_run_request_truncation_strategy_type import CreateRunRequestTruncationStrategyType
    from .create_thread_and_run_request_model import CreateThreadAndRunRequestModel
    from .create_thread_and_run_request_model_one import CreateThreadAndRunRequestModelOne
    from .create_thread_and_run_request_response_format import CreateThreadAndRunRequestResponseFormat
    from .create_thread_and_run_request_response_format_zero import CreateThreadAndRunRequestResponseFormatZero
    from .create_thread_and_run_request_tool_choice import CreateThreadAndRunRequestToolChoice
    from .create_thread_and_run_request_tool_choice_zero import CreateThreadAndRunRequestToolChoiceZero
    from .create_thread_and_run_request_tool_resources import CreateThreadAndRunRequestToolResources
    from .create_thread_and_run_request_tool_resources_code_interpreter import (
        CreateThreadAndRunRequestToolResourcesCodeInterpreter,
    )
    from .create_thread_and_run_request_tool_resources_file_search import (
        CreateThreadAndRunRequestToolResourcesFileSearch,
    )
    from .create_thread_and_run_request_tools_item import (
        CreateThreadAndRunRequestToolsItem,
        CreateThreadAndRunRequestToolsItem_CodeInterpreter,
        CreateThreadAndRunRequestToolsItem_FileSearch,
        CreateThreadAndRunRequestToolsItem_Function,
    )
    from .create_thread_and_run_request_truncation_strategy import CreateThreadAndRunRequestTruncationStrategy
    from .create_thread_and_run_request_truncation_strategy_type import CreateThreadAndRunRequestTruncationStrategyType
    from .get_run_step_request_include_item import GetRunStepRequestIncludeItem
    from .list_assistants_request_order import ListAssistantsRequestOrder
    from .list_messages_request_order import ListMessagesRequestOrder
    from .list_run_steps_request_include_item import ListRunStepsRequestIncludeItem
    from .list_run_steps_request_order import ListRunStepsRequestOrder
    from .list_runs_request_order import ListRunsRequestOrder
    from .modify_assistant_request_model import ModifyAssistantRequestModel
    from .modify_assistant_request_response_format import ModifyAssistantRequestResponseFormat
    from .modify_assistant_request_response_format_zero import ModifyAssistantRequestResponseFormatZero
    from .modify_assistant_request_tool_resources import ModifyAssistantRequestToolResources
    from .modify_assistant_request_tool_resources_code_interpreter import (
        ModifyAssistantRequestToolResourcesCodeInterpreter,
    )
    from .modify_assistant_request_tool_resources_file_search import ModifyAssistantRequestToolResourcesFileSearch
    from .modify_assistant_request_tools_item import (
        ModifyAssistantRequestToolsItem,
        ModifyAssistantRequestToolsItem_CodeInterpreter,
        ModifyAssistantRequestToolsItem_FileSearch,
        ModifyAssistantRequestToolsItem_Function,
    )
    from .modify_thread_request_tool_resources import ModifyThreadRequestToolResources
    from .modify_thread_request_tool_resources_code_interpreter import ModifyThreadRequestToolResourcesCodeInterpreter
    from .modify_thread_request_tool_resources_file_search import ModifyThreadRequestToolResourcesFileSearch
    from .submit_tool_outputs_run_request_tool_outputs_item import SubmitToolOutputsRunRequestToolOutputsItem
_dynamic_imports: typing.Dict[str, str] = {
    "CreateAssistantRequestModel": ".create_assistant_request_model",
    "CreateAssistantRequestResponseFormat": ".create_assistant_request_response_format",
    "CreateAssistantRequestResponseFormatZero": ".create_assistant_request_response_format_zero",
    "CreateAssistantRequestToolResources": ".create_assistant_request_tool_resources",
    "CreateAssistantRequestToolResourcesCodeInterpreter": ".create_assistant_request_tool_resources_code_interpreter",
    "CreateAssistantRequestToolResourcesFileSearch": ".create_assistant_request_tool_resources_file_search",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItem": ".create_assistant_request_tool_resources_file_search_vector_stores_item",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_auto",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static_static",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static": ".create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy",
    "CreateAssistantRequestToolsItem": ".create_assistant_request_tools_item",
    "CreateAssistantRequestToolsItem_CodeInterpreter": ".create_assistant_request_tools_item",
    "CreateAssistantRequestToolsItem_FileSearch": ".create_assistant_request_tools_item",
    "CreateAssistantRequestToolsItem_Function": ".create_assistant_request_tools_item",
    "CreateRunRequestIncludeItem": ".create_run_request_include_item",
    "CreateRunRequestModel": ".create_run_request_model",
    "CreateRunRequestResponseFormat": ".create_run_request_response_format",
    "CreateRunRequestResponseFormatZero": ".create_run_request_response_format_zero",
    "CreateRunRequestToolChoice": ".create_run_request_tool_choice",
    "CreateRunRequestToolChoiceZero": ".create_run_request_tool_choice_zero",
    "CreateRunRequestToolsItem": ".create_run_request_tools_item",
    "CreateRunRequestToolsItem_CodeInterpreter": ".create_run_request_tools_item",
    "CreateRunRequestToolsItem_FileSearch": ".create_run_request_tools_item",
    "CreateRunRequestToolsItem_Function": ".create_run_request_tools_item",
    "CreateRunRequestTruncationStrategy": ".create_run_request_truncation_strategy",
    "CreateRunRequestTruncationStrategyType": ".create_run_request_truncation_strategy_type",
    "CreateThreadAndRunRequestModel": ".create_thread_and_run_request_model",
    "CreateThreadAndRunRequestModelOne": ".create_thread_and_run_request_model_one",
    "CreateThreadAndRunRequestResponseFormat": ".create_thread_and_run_request_response_format",
    "CreateThreadAndRunRequestResponseFormatZero": ".create_thread_and_run_request_response_format_zero",
    "CreateThreadAndRunRequestToolChoice": ".create_thread_and_run_request_tool_choice",
    "CreateThreadAndRunRequestToolChoiceZero": ".create_thread_and_run_request_tool_choice_zero",
    "CreateThreadAndRunRequestToolResources": ".create_thread_and_run_request_tool_resources",
    "CreateThreadAndRunRequestToolResourcesCodeInterpreter": ".create_thread_and_run_request_tool_resources_code_interpreter",
    "CreateThreadAndRunRequestToolResourcesFileSearch": ".create_thread_and_run_request_tool_resources_file_search",
    "CreateThreadAndRunRequestToolsItem": ".create_thread_and_run_request_tools_item",
    "CreateThreadAndRunRequestToolsItem_CodeInterpreter": ".create_thread_and_run_request_tools_item",
    "CreateThreadAndRunRequestToolsItem_FileSearch": ".create_thread_and_run_request_tools_item",
    "CreateThreadAndRunRequestToolsItem_Function": ".create_thread_and_run_request_tools_item",
    "CreateThreadAndRunRequestTruncationStrategy": ".create_thread_and_run_request_truncation_strategy",
    "CreateThreadAndRunRequestTruncationStrategyType": ".create_thread_and_run_request_truncation_strategy_type",
    "GetRunStepRequestIncludeItem": ".get_run_step_request_include_item",
    "ListAssistantsRequestOrder": ".list_assistants_request_order",
    "ListMessagesRequestOrder": ".list_messages_request_order",
    "ListRunStepsRequestIncludeItem": ".list_run_steps_request_include_item",
    "ListRunStepsRequestOrder": ".list_run_steps_request_order",
    "ListRunsRequestOrder": ".list_runs_request_order",
    "ModifyAssistantRequestModel": ".modify_assistant_request_model",
    "ModifyAssistantRequestResponseFormat": ".modify_assistant_request_response_format",
    "ModifyAssistantRequestResponseFormatZero": ".modify_assistant_request_response_format_zero",
    "ModifyAssistantRequestToolResources": ".modify_assistant_request_tool_resources",
    "ModifyAssistantRequestToolResourcesCodeInterpreter": ".modify_assistant_request_tool_resources_code_interpreter",
    "ModifyAssistantRequestToolResourcesFileSearch": ".modify_assistant_request_tool_resources_file_search",
    "ModifyAssistantRequestToolsItem": ".modify_assistant_request_tools_item",
    "ModifyAssistantRequestToolsItem_CodeInterpreter": ".modify_assistant_request_tools_item",
    "ModifyAssistantRequestToolsItem_FileSearch": ".modify_assistant_request_tools_item",
    "ModifyAssistantRequestToolsItem_Function": ".modify_assistant_request_tools_item",
    "ModifyThreadRequestToolResources": ".modify_thread_request_tool_resources",
    "ModifyThreadRequestToolResourcesCodeInterpreter": ".modify_thread_request_tool_resources_code_interpreter",
    "ModifyThreadRequestToolResourcesFileSearch": ".modify_thread_request_tool_resources_file_search",
    "SubmitToolOutputsRunRequestToolOutputsItem": ".submit_tool_outputs_run_request_tool_outputs_item",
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
    "CreateAssistantRequestModel",
    "CreateAssistantRequestResponseFormat",
    "CreateAssistantRequestResponseFormatZero",
    "CreateAssistantRequestToolResources",
    "CreateAssistantRequestToolResourcesCodeInterpreter",
    "CreateAssistantRequestToolResourcesFileSearch",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItem",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyAuto",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStatic",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto",
    "CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static",
    "CreateAssistantRequestToolsItem",
    "CreateAssistantRequestToolsItem_CodeInterpreter",
    "CreateAssistantRequestToolsItem_FileSearch",
    "CreateAssistantRequestToolsItem_Function",
    "CreateRunRequestIncludeItem",
    "CreateRunRequestModel",
    "CreateRunRequestResponseFormat",
    "CreateRunRequestResponseFormatZero",
    "CreateRunRequestToolChoice",
    "CreateRunRequestToolChoiceZero",
    "CreateRunRequestToolsItem",
    "CreateRunRequestToolsItem_CodeInterpreter",
    "CreateRunRequestToolsItem_FileSearch",
    "CreateRunRequestToolsItem_Function",
    "CreateRunRequestTruncationStrategy",
    "CreateRunRequestTruncationStrategyType",
    "CreateThreadAndRunRequestModel",
    "CreateThreadAndRunRequestModelOne",
    "CreateThreadAndRunRequestResponseFormat",
    "CreateThreadAndRunRequestResponseFormatZero",
    "CreateThreadAndRunRequestToolChoice",
    "CreateThreadAndRunRequestToolChoiceZero",
    "CreateThreadAndRunRequestToolResources",
    "CreateThreadAndRunRequestToolResourcesCodeInterpreter",
    "CreateThreadAndRunRequestToolResourcesFileSearch",
    "CreateThreadAndRunRequestToolsItem",
    "CreateThreadAndRunRequestToolsItem_CodeInterpreter",
    "CreateThreadAndRunRequestToolsItem_FileSearch",
    "CreateThreadAndRunRequestToolsItem_Function",
    "CreateThreadAndRunRequestTruncationStrategy",
    "CreateThreadAndRunRequestTruncationStrategyType",
    "GetRunStepRequestIncludeItem",
    "ListAssistantsRequestOrder",
    "ListMessagesRequestOrder",
    "ListRunStepsRequestIncludeItem",
    "ListRunStepsRequestOrder",
    "ListRunsRequestOrder",
    "ModifyAssistantRequestModel",
    "ModifyAssistantRequestResponseFormat",
    "ModifyAssistantRequestResponseFormatZero",
    "ModifyAssistantRequestToolResources",
    "ModifyAssistantRequestToolResourcesCodeInterpreter",
    "ModifyAssistantRequestToolResourcesFileSearch",
    "ModifyAssistantRequestToolsItem",
    "ModifyAssistantRequestToolsItem_CodeInterpreter",
    "ModifyAssistantRequestToolsItem_FileSearch",
    "ModifyAssistantRequestToolsItem_Function",
    "ModifyThreadRequestToolResources",
    "ModifyThreadRequestToolResourcesCodeInterpreter",
    "ModifyThreadRequestToolResourcesFileSearch",
    "SubmitToolOutputsRunRequestToolOutputsItem",
]
