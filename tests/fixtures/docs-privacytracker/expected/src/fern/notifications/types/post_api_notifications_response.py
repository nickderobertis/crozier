

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostApiNotificationsResponse(UniversalBaseModel):
    success: bool
    flipped: typing.Optional[int] = pydantic.Field(default=None)
    """
    `mark_unread` only. How many notifications the ids
    matched, counting any that were already unread. 0 when
    `ids` has no usable entries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
