

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ManufacturerObject(UniversalBaseModel):
    """
    Manufacturer information
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of manufacturer
    """

    website: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to website
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
