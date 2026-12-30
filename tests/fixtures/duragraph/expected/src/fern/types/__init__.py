



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .assistant_response import AssistantResponse
    from .assistant_schema_response import AssistantSchemaResponse
    from .assistant_version_response import AssistantVersionResponse
    from .command import Command
    from .copy_thread_response import CopyThreadResponse
    from .count_response import CountResponse
    from .create_run_request import CreateRunRequest
    from .create_run_request_stream_mode_item import CreateRunRequestStreamModeItem
    from .create_run_response import CreateRunResponse
    from .create_run_response_status import CreateRunResponseStatus
    from .create_thread_response import CreateThreadResponse
    from .error_response import ErrorResponse
    from .get_run_response import GetRunResponse
    from .get_run_response_status import GetRunResponseStatus
    from .interrupt_response import InterruptResponse
    from .interrupt_response_interrupt_type import InterruptResponseInterruptType
    from .list_assistants_response import ListAssistantsResponse
    from .list_threads_response import ListThreadsResponse
    from .message_response import MessageResponse
    from .send_message import SendMessage
    from .server_info import ServerInfo
    from .stream_event import StreamEvent
    from .stream_event_event import StreamEventEvent
    from .submit_tool_outputs_request import SubmitToolOutputsRequest
    from .thread_history_entry import ThreadHistoryEntry
    from .thread_response import ThreadResponse
    from .thread_state_response import ThreadStateResponse
    from .tool_output import ToolOutput
_dynamic_imports: typing.Dict[str, str] = {
    "AssistantResponse": ".assistant_response",
    "AssistantSchemaResponse": ".assistant_schema_response",
    "AssistantVersionResponse": ".assistant_version_response",
    "Command": ".command",
    "CopyThreadResponse": ".copy_thread_response",
    "CountResponse": ".count_response",
    "CreateRunRequest": ".create_run_request",
    "CreateRunRequestStreamModeItem": ".create_run_request_stream_mode_item",
    "CreateRunResponse": ".create_run_response",
    "CreateRunResponseStatus": ".create_run_response_status",
    "CreateThreadResponse": ".create_thread_response",
    "ErrorResponse": ".error_response",
    "GetRunResponse": ".get_run_response",
    "GetRunResponseStatus": ".get_run_response_status",
    "InterruptResponse": ".interrupt_response",
    "InterruptResponseInterruptType": ".interrupt_response_interrupt_type",
    "ListAssistantsResponse": ".list_assistants_response",
    "ListThreadsResponse": ".list_threads_response",
    "MessageResponse": ".message_response",
    "SendMessage": ".send_message",
    "ServerInfo": ".server_info",
    "StreamEvent": ".stream_event",
    "StreamEventEvent": ".stream_event_event",
    "SubmitToolOutputsRequest": ".submit_tool_outputs_request",
    "ThreadHistoryEntry": ".thread_history_entry",
    "ThreadResponse": ".thread_response",
    "ThreadStateResponse": ".thread_state_response",
    "ToolOutput": ".tool_output",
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
    "AssistantResponse",
    "AssistantSchemaResponse",
    "AssistantVersionResponse",
    "Command",
    "CopyThreadResponse",
    "CountResponse",
    "CreateRunRequest",
    "CreateRunRequestStreamModeItem",
    "CreateRunResponse",
    "CreateRunResponseStatus",
    "CreateThreadResponse",
    "ErrorResponse",
    "GetRunResponse",
    "GetRunResponseStatus",
    "InterruptResponse",
    "InterruptResponseInterruptType",
    "ListAssistantsResponse",
    "ListThreadsResponse",
    "MessageResponse",
    "SendMessage",
    "ServerInfo",
    "StreamEvent",
    "StreamEventEvent",
    "SubmitToolOutputsRequest",
    "ThreadHistoryEntry",
    "ThreadResponse",
    "ThreadStateResponse",
    "ToolOutput",
]
