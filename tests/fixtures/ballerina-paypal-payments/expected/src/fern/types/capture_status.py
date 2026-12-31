

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capture_status_details import CaptureStatusDetails
from .capture_status_status import CaptureStatusStatus


class CaptureStatus(UniversalBaseModel):
    """
    The status of a captured payment.
    """

    status: typing.Optional[CaptureStatusStatus] = pydantic.Field(default=None)
    """
    The status of the captured payment.
    """

    status_details: typing.Optional[CaptureStatusDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
