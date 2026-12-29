

import typing

from .open_ai_chat_model_request import OpenAiChatModelRequest
from .tgi_chat_model_request import TgiChatModelRequest

ServiceConfigurationRequestModel = typing.Union[TgiChatModelRequest, OpenAiChatModelRequest, str]
