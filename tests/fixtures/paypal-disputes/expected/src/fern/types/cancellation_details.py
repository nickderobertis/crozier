

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cancellation_details_cancellation_mode import CancellationDetailsCancellationMode
from .date_time import DateTime


class CancellationDetails(UniversalBaseModel):
    """
    The cancellation details.
    """

    cancellation_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time of the cancellation, in [Internet date and time format](http://tools.ietf.org/html/rfc3339#section-5.6).
    """

    cancellation_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cancellation number.
    """

    cancelled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the dispute was canceled.
    """

    cancellation_mode: typing.Optional[CancellationDetailsCancellationMode] = pydantic.Field(default=None)
    """
    Indicates the mode used for order cancellation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
