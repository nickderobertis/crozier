

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .validate import Validate


class NestedModelException(UniversalBaseModel):
    server_message: typing_extensions.Annotated[
        str, FieldMetadata(alias="ServerMessage"), pydantic.Field(alias="ServerMessage")
    ]
    server_code: typing_extensions.Annotated[str, FieldMetadata(alias="ServerCode"), pydantic.Field(alias="ServerCode")]
    model: Validate

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
