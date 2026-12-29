

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_condition import ThrottleCondition


class HeaderCondition(ThrottleCondition):
    header_name: typing_extensions.Annotated[str, FieldMetadata(alias="headerName"), pydantic.Field(alias="headerName")]
    header_value: typing_extensions.Annotated[
        str, FieldMetadata(alias="headerValue"), pydantic.Field(alias="headerValue")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
