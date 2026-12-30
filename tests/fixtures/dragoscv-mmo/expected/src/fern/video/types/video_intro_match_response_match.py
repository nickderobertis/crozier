

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class VideoIntroMatchResponseMatch(UniversalBaseModel):
    start_sec: typing_extensions.Annotated[int, FieldMetadata(alias="startSec"), pydantic.Field(alias="startSec")]
    end_sec: typing_extensions.Annotated[int, FieldMetadata(alias="endSec"), pydantic.Field(alias="endSec")]
    confidence: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
