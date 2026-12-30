

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AudioDevice(UniversalBaseModel):
    id: int
    name: str
    input_channels: typing_extensions.Annotated[
        int, FieldMetadata(alias="inputChannels"), pydantic.Field(alias="inputChannels")
    ]
    output_channels: typing_extensions.Annotated[
        int, FieldMetadata(alias="outputChannels"), pydantic.Field(alias="outputChannels")
    ]
    duplex_channels: typing_extensions.Annotated[
        int, FieldMetadata(alias="duplexChannels"), pydantic.Field(alias="duplexChannels")
    ]
    is_default_input: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isDefaultInput"), pydantic.Field(alias="isDefaultInput")
    ]
    is_default_output: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isDefaultOutput"), pydantic.Field(alias="isDefaultOutput")
    ]
    sample_rates: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="sampleRates"), pydantic.Field(alias="sampleRates")
    ]
    preferred_sample_rate: typing_extensions.Annotated[
        int, FieldMetadata(alias="preferredSampleRate"), pydantic.Field(alias="preferredSampleRate")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
