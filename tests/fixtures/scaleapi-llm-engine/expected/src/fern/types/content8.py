

import typing

from .chat_completion_request_message_content_part_text import ChatCompletionRequestMessageContentPartText

Content8 = typing.List[ChatCompletionRequestMessageContentPartText]
"""
An array of content parts with a defined type. Supported options differ based on the [model](/docs/models) being used to generate the response. Can contain text inputs.
"""
