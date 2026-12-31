

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class ReturnresponsewithenumsResponseAttributes(UniversalBaseModel):
    exclusive_maximum: typing_extensions.Annotated[
        bool, FieldMetadata(alias="exclusiveMaximum"), pydantic.Field(alias="exclusiveMaximum")
    ]
    exclusive_minimum: typing_extensions.Annotated[
        bool, FieldMetadata(alias="exclusiveMinimum"), pydantic.Field(alias="exclusiveMinimum")
    ]
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
