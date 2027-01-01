

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .refund_status_details_reason import RefundStatusDetailsReason


class RefundStatusDetails(UniversalBaseModel):
    """
    The details of the refund status.
    """

    reason: typing.Optional[RefundStatusDetailsReason] = pydantic.Field(default=None)
    """
    The reason why the refund has the `PENDING` or `FAILED` status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
