

import typing

from .chat_completion_request_message_content_part_text import ChatCompletionRequestMessageContentPartText

ChatCompletionRequestDeveloperMessageContent = typing.Union[
    str, typing.List[ChatCompletionRequestMessageContentPartText]
]
