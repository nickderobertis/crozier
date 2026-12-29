

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .solar_system_object_name import SolarSystemObjectName


class SpecialCoordinates(UniversalBaseModel):
    """
    Planet represents the argument for SKA scheduling block.
    """

    name: SolarSystemObjectName

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
