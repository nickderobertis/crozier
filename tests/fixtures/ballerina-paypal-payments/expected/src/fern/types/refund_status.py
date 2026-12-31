

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .refund_status_details import RefundStatusDetails
from .refund_status_status import RefundStatusStatus


class RefundStatus(UniversalBaseModel):
    """
    The refund status.
    """

    status: typing.Optional[RefundStatusStatus] = pydantic.Field(default=None)
    """
    The status of the refund.
    """

    status_details: typing.Optional[RefundStatusDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
