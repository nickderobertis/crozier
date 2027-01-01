

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateFramePassResponse(UniversalBaseModel):
    expires_at: dt.datetime = pydantic.Field()
    """
    When the pass in `url` stops being redeemable.
    """

    url: str = pydantic.Field()
    """
    The frame's address: `/.latere/frame` on the host of `address`, with the pass and the path to show. Use it once, as it is.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
