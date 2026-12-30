

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_limit import ThrottleLimit


class RequestCountLimit(ThrottleLimit):
    request_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="requestCount"), pydantic.Field(alias="requestCount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
