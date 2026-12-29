

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cancellation_details import CancellationDetails
from .money import Money


class CanceledRecurringBilling(UniversalBaseModel):
    """
    The recurring billing canceled details.
    """

    expected_refund: typing.Optional[Money] = None
    cancellation_details: typing.Optional[CancellationDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
