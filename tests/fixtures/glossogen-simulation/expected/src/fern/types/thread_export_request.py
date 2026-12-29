

import typing

from .anthropic_request import AnthropicRequest
from .open_ai_request import OpenAiRequest

ThreadExportRequest = typing.Union[AnthropicRequest, OpenAiRequest]
