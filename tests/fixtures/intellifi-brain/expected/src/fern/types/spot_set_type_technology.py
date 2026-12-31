

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_technology_type import SpotSetTypeTechnologyType
from .technology import Technology


class SpotSetTypeTechnology(UniversalBaseModel):
    item_technology: typing.Optional[Technology] = None
    type: typing.Optional[SpotSetTypeTechnologyType] = pydantic.Field(default=None)
    """
    Spot set type `technology`; Matches Items with the same Technology as specified by this set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
