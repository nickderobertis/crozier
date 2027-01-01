

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .characteristic_object import CharacteristicObject


class FeatureObject(UniversalBaseModel):
    """
    Meta-data for functionality.
    """

    characteristics: typing.Optional[typing.List[CharacteristicObject]] = pydantic.Field(default=None)
    """
    Meta-data container for the individual characteristics a certain feature is composed of.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive human readable unique identifier for a feature.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
