

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_policy import ThrottlePolicy


class CustomRule(ThrottlePolicy):
    key_template: typing_extensions.Annotated[
        str, FieldMetadata(alias="keyTemplate"), pydantic.Field(alias="keyTemplate")
    ]
    siddhi_query: typing_extensions.Annotated[
        str, FieldMetadata(alias="siddhiQuery"), pydantic.Field(alias="siddhiQuery")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
