

import typing

from .chat_completion_request_user_message_content_part import ChatCompletionRequestUserMessageContentPart

Content4 = typing.List[ChatCompletionRequestUserMessageContentPart]
"""
An array of content parts with a defined type. Supported options differ based on the [model](/docs/models) being used to generate the response. Can contain text, image, or audio inputs.
"""
