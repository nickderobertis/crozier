

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_condition import ThrottleCondition


class QueryParameterCondition(ThrottleCondition):
    parameter_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="parameterName"), pydantic.Field(alias="parameterName")
    ]
    parameter_value: typing_extensions.Annotated[
        str, FieldMetadata(alias="parameterValue"), pydantic.Field(alias="parameterValue")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
