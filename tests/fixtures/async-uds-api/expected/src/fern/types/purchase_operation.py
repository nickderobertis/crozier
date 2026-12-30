

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PurchaseOperation(UniversalBaseModel):
    """
    Customer UID in the UDS.
    """

    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total bill amount without discount.
    """

    cash: typing.Optional[float] = pydantic.Field(default=None)
    """
    Payment amount (in currency units).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
