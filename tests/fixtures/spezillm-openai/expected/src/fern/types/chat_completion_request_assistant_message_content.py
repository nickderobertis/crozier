

import typing

from .chat_completion_request_assistant_message_content_part import ChatCompletionRequestAssistantMessageContentPart

ChatCompletionRequestAssistantMessageContent = typing.Union[
    str, typing.List[ChatCompletionRequestAssistantMessageContentPart]
]
