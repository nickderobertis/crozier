

import typing

from .assistant_object_response_format_zero import AssistantObjectResponseFormatZero
from .response_format_json_object import ResponseFormatJsonObject
from .response_format_json_schema import ResponseFormatJsonSchema
from .response_format_text import ResponseFormatText

AssistantObjectResponseFormat = typing.Union[
    AssistantObjectResponseFormatZero, ResponseFormatText, ResponseFormatJsonObject, ResponseFormatJsonSchema
]
