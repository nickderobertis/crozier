

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_status_details_reason import CaptureStatusDetailsReason


class CaptureStatusDetails(UniversalBaseModel):
    """
    The details of the captured payment status.
    """

    reason: typing.Optional[CaptureStatusDetailsReason] = pydantic.Field(default=None)
    """
    The reason why the captured payment status is `PENDING` or `DENIED`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
