

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeliveryCase(UniversalBaseModel):
    """
    Delivery information.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Delivery name.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    Cost of delivery.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
