

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_any_type import SpotSetTypeAnyType


class SpotSetTypeAny(UniversalBaseModel):
    type: typing.Optional[SpotSetTypeAnyType] = pydantic.Field(default=None)
    """
    Spot set type `any`; A wildcard that matches all type of items
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
