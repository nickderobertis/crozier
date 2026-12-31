

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .activity_timestamps import ActivityTimestamps
from .refund_all_of2 import RefundAllOf2
from .refund_status import RefundStatus


class Refund(RefundStatus, RefundAllOf2, ActivityTimestamps):
    """
    The refund information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
