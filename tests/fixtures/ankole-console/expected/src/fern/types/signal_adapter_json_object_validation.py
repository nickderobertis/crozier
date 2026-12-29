

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .localized_text import LocalizedText


class SignalAdapterJsonObjectValidation(UniversalBaseModel):
    message: LocalizedText
    required_string_properties: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="requiredStringProperties"),
        pydantic.Field(alias="requiredStringProperties"),
    ] = None
    string_prefixes: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="stringPrefixes"),
        pydantic.Field(alias="stringPrefixes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
