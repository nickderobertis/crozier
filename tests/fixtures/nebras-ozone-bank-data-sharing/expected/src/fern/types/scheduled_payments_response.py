

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_scheduled_payment import CbuaeScheduledPayment
from .meta import Meta


class ScheduledPaymentsResponse(UniversalBaseModel):
    """
    A descriptor for scheduled payments.
    This is a composite object that may be expanded in the future to support
    additional scheduled payment types for new API standards and account types.
    """

    data: typing.Optional[typing.List[CbuaeScheduledPayment]] = pydantic.Field(default=None)
    """
    Primary data for the resource
    """

    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
