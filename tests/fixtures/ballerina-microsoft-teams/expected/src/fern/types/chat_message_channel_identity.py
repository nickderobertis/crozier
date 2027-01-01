

import typing

from .channel_identity import ChannelIdentity

ChatMessageChannelIdentity = typing.Union[ChannelIdentity, typing.Optional[typing.Dict[str, typing.Any]]]
