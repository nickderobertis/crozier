

import typing

from .event_message_detail import EventMessageDetail

ChatMessageEventDetail = typing.Union[EventMessageDetail, typing.Optional[typing.Dict[str, typing.Any]]]
