

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_areacode_type import SpotSetTypeAreacodeType


class SpotSetTypeAreacode(UniversalBaseModel):
    area_code: typing.Optional[int] = pydantic.Field(default=None)
    """
    Area Code
    """

    type: typing.Optional[SpotSetTypeAreacodeType] = pydantic.Field(default=None)
    """
    Spot set type `areacode`; Matches Item with the same Area Code as specified by this set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
