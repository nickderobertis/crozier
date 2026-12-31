

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_codelength_type import SpotSetTypeCodelengthType


class SpotSetTypeCodelength(UniversalBaseModel):
    length_bits: typing.Optional[int] = pydantic.Field(default=None)
    """
    The length of the item code in bits
    """

    type: typing.Optional[SpotSetTypeCodelengthType] = pydantic.Field(default=None)
    """
    Spot set type `codelength`; Matches all Item codes that have the exact same length in bits as specified by this value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
