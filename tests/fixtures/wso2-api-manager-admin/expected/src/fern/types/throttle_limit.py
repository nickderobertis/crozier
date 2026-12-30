

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .throttle_limit_type import ThrottleLimitType


class ThrottleLimit(UniversalBaseModel):
    time_unit: typing_extensions.Annotated[str, FieldMetadata(alias="timeUnit"), pydantic.Field(alias="timeUnit")]
    type: ThrottleLimitType
    unit_time: typing_extensions.Annotated[int, FieldMetadata(alias="unitTime"), pydantic.Field(alias="unitTime")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
