

import typing

from .chat_completion_request_system_message_content_part import ChatCompletionRequestSystemMessageContentPart

ChatCompletionRequestSystemMessageContent = typing.Union[
    str, typing.List[ChatCompletionRequestSystemMessageContentPart]
]
