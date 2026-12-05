

import typing

from .chat_completion_request_message_content_part_text import ChatCompletionRequestMessageContentPartText

Content1 = typing.List[ChatCompletionRequestMessageContentPartText]
"""
An array of content parts with a defined type. For developer messages, only type `text` is supported.
"""
