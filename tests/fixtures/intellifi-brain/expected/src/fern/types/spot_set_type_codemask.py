

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_codemask_type import SpotSetTypeCodemaskType


class SpotSetTypeCodemask(UniversalBaseModel):
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item code
    """

    mask: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mask which part of the code should match.
    """

    type: typing.Optional[SpotSetTypeCodemaskType] = pydantic.Field(default=None)
    """
    Spot set type `codemask`; Matches all Items that return true as a result of using the following equation ((Item.code & Item.mask) == (Set.code & Set.mask)).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
