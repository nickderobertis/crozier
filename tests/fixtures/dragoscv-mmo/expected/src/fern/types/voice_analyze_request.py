

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VoiceAnalyzeRequest(UniversalBaseModel):
    expected_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="expectedText"), pydantic.Field(alias="expectedText")
    ] = None
    language: typing.Optional[str] = None
    intent: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
