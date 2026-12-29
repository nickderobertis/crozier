

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class RefundDetails(UniversalBaseModel):
    """
    The refund details.
    """

    allowed_refund_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The maximum refundable amount.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
