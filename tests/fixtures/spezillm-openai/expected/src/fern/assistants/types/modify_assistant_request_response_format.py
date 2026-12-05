

import typing

from ...types.response_format_json_object import ResponseFormatJsonObject
from ...types.response_format_json_schema import ResponseFormatJsonSchema
from ...types.response_format_text import ResponseFormatText
from .modify_assistant_request_response_format_zero import ModifyAssistantRequestResponseFormatZero

ModifyAssistantRequestResponseFormat = typing.Union[
    ModifyAssistantRequestResponseFormatZero, ResponseFormatText, ResponseFormatJsonObject, ResponseFormatJsonSchema
]
