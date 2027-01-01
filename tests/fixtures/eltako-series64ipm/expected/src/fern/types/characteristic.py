

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .characteristic_value import CharacteristicValue


class Characteristic(UniversalBaseModel):
    """
    Device characteristic
    """

    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the characteristic specified within the product database.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Discriminator to specify the Characteristic.
    """

    value: typing.Optional[CharacteristicValue] = pydantic.Field(default=None)
    """
    Value of the characteristic
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
