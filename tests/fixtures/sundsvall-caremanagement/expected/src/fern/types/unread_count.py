

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UnreadCount(UniversalBaseModel):
    """
    The number of unread messages in the errand's conversation for the calling side
    """

    unread_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="unreadCount"),
        pydantic.Field(
            alias="unreadCount",
            description="Number of messages addressed to the caller that the caller has not yet marked as read",
        ),
    ] = None
    """
    Number of messages addressed to the caller that the caller has not yet marked as read
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
