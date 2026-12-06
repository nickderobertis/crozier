

import typing

from .response_format_json_object import ResponseFormatJsonObject
from .response_format_json_schema import ResponseFormatJsonSchema
from .response_format_text import ResponseFormatText
from .run_object_response_format_zero import RunObjectResponseFormatZero

RunObjectResponseFormat = typing.Union[
    RunObjectResponseFormatZero, ResponseFormatText, ResponseFormatJsonObject, ResponseFormatJsonSchema
]
