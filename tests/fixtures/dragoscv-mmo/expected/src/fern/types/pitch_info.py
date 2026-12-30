

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PitchInfo(UniversalBaseModel):
    frequency: float
    midi: float
    exact_midi: typing_extensions.Annotated[float, FieldMetadata(alias="exactMidi"), pydantic.Field(alias="exactMidi")]
    confidence: float
    cents: float
    rms: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
