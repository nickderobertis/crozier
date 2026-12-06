

import typing

from .create_message_request_content_one_item import CreateMessageRequestContentOneItem

CreateMessageRequestContent = typing.Union[str, typing.List[CreateMessageRequestContentOneItem]]
