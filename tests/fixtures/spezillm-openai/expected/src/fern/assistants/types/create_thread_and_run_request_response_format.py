

import typing

from ...types.response_format_json_object import ResponseFormatJsonObject
from ...types.response_format_json_schema import ResponseFormatJsonSchema
from ...types.response_format_text import ResponseFormatText
from .create_thread_and_run_request_response_format_zero import CreateThreadAndRunRequestResponseFormatZero

CreateThreadAndRunRequestResponseFormat = typing.Union[
    CreateThreadAndRunRequestResponseFormatZero, ResponseFormatText, ResponseFormatJsonObject, ResponseFormatJsonSchema
]
