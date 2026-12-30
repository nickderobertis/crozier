

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .throttle_limit_events import ThrottleLimitEvents


class Throttle(UniversalBaseModel):
    limit_events: typing_extensions.Annotated[
        typing.Optional[ThrottleLimitEvents], FieldMetadata(alias="limitEvents"), pydantic.Field(alias="limitEvents")
    ] = None
    is_limit_hit: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isLimitHit"), pydantic.Field(alias="isLimitHit")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
