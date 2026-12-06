

import typing

from .chat_completion_request_system_message_content_part import ChatCompletionRequestSystemMessageContentPart

Content2 = typing.List[ChatCompletionRequestSystemMessageContentPart]
"""
An array of content parts with a defined type. For system messages, only type `text` is supported.
"""
