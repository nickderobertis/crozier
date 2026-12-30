

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoStorageLoudnessData(UniversalBaseModel):
    """
    Measurement of loudness. Next tag = 3
    """

    itu1770loudness_db: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="itu1770LoudnessDb"),
        pydantic.Field(alias="itu1770LoudnessDb", description="Loudness measured using ITU-R BS. 1770"),
    ] = None
    """
    Loudness measured using ITU-R BS. 1770
    """

    perceptual_loudness_db: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="perceptualLoudnessDb"),
        pydantic.Field(
            alias="perceptualLoudnessDb", description="Perceived loudness of audio measured using replaygain."
        ),
    ] = None
    """
    Perceived loudness of audio measured using replaygain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
