

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patched_trait_value_type import PatchedTraitValueType


class PatchedTrait(UniversalBaseModel):
    id: typing.Optional[int] = None
    trait_key: typing.Optional[str] = None
    value_type: typing.Optional[PatchedTraitValueType] = None
    integer_value: typing.Optional[int] = None
    string_value: typing.Optional[str] = None
    boolean_value: typing.Optional[bool] = None
    float_value: typing.Optional[float] = None
    created_date: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
