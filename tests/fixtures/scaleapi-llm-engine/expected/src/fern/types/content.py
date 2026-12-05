

import typing

from .chat_completion_request_assistant_message_content_part import ChatCompletionRequestAssistantMessageContentPart

Content = typing.Optional[typing.List[ChatCompletionRequestAssistantMessageContentPart]]
"""
An array of content parts with a defined type. Can be one or more of type `text`, or exactly one of type `refusal`.
"""
