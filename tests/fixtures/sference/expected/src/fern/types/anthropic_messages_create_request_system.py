

import typing

from .anthropic_text_block import AnthropicTextBlock

AnthropicMessagesCreateRequestSystem = typing.Union[
    str, typing.List[AnthropicTextBlock], typing.List[typing.Dict[str, typing.Any]]
]
