

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .location import Location


class LocationRuleConditionsZeroFromLocation(UniversalBaseModel):
    from_location: typing.Optional[Location] = pydantic.Field(default=None)
    """
    Rule applies to moves at or away from this location.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
