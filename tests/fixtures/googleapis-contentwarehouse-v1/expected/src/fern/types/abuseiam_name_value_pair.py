

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AbuseiamNameValuePair(UniversalBaseModel):
    name: typing.Optional[str] = None
    non_utf8value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nonUtf8Value"), pydantic.Field(alias="nonUtf8Value")
    ] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
