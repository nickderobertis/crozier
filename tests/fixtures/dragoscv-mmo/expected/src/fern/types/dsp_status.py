

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DspStatus(UniversalBaseModel):
    ratio: float
    target_ratio: typing_extensions.Annotated[
        float, FieldMetadata(alias="targetRatio"), pydantic.Field(alias="targetRatio")
    ]
    source_midi: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="sourceMidi"), pydantic.Field(alias="sourceMidi")
    ] = None
    target_midi: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="targetMidi"), pydantic.Field(alias="targetMidi")
    ] = None
    rms: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
