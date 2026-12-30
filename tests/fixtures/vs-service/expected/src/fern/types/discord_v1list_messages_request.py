

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DiscordV1ListMessagesRequest(UniversalBaseModel):
    channel_id: str = pydantic.Field()
    """
    Discord channel ID.
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of messages. Allowed range: [1, 100].
    """

    before: typing.Optional[str] = pydantic.Field(default=None)
    """
    Message ID to fetch before (for pagination).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
