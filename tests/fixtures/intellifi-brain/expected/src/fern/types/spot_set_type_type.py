

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .item_type import ItemType
from .spot_set_type_type_type import SpotSetTypeTypeType


class SpotSetTypeType(UniversalBaseModel):
    item_type: typing.Optional[ItemType] = None
    type: typing.Optional[SpotSetTypeTypeType] = pydantic.Field(default=None)
    """
    Spot set type `type`; Matches Items with the same Type as specified by this set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
