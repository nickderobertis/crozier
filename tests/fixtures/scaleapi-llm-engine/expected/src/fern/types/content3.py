

import typing

from .chat_completion_request_tool_message_content_part import ChatCompletionRequestToolMessageContentPart

Content3 = typing.List[ChatCompletionRequestToolMessageContentPart]
"""
An array of content parts with a defined type. For tool messages, only type `text` is supported.
"""
