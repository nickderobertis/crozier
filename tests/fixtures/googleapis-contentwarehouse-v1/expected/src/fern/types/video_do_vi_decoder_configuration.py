

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoDoViDecoderConfiguration(UniversalBaseModel):
    """
    Decoder configuration for Dolby Vision encoded by any codec. Dolby Vision defines a separate profile & level hierarchy regardless of the base codec. See Dolby Vision profiles, levels and compatibility: https://dolby.my.salesforce.com/sfc/p/#700000009YuG/a/4u000000l6G4/4R18riPaaW3gxpVx7XwyQLdEITLFjB.w.Si0LoQR5j8 Dolby Vision DASH streaming: https://professional.dolby.com/siteassets/content-creation/dolby-vision-for-content-creators/dolbyvisioninmpegdashspecification_v2_0_public_20190107.pdf HTTP Live Streaming: https://professional.dolby.com/siteassets/content-creation/dolby-vision-for-content-creators/dolby-vision-streams-within-the-http-live-streaming-format-v2.0-13-november-2018.pdf Dolby Vision bitstreams: https://professional.dolby.com/siteassets/pdfs/dolbyvisionstreamsinisobmffspecification-v2.1.2.pdf
    """

    bl_present_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="blPresentFlag"),
        pydantic.Field(alias="blPresentFlag", description="If a track contains the base layer substream."),
    ] = None
    """
    If a track contains the base layer substream.
    """

    dv_bl_signal_compatibility_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dvBlSignalCompatibilityId"),
        pydantic.Field(
            alias="dvBlSignalCompatibilityId",
            description="Whether the stream is compatible with other sets of standard.",
        ),
    ] = None
    """
    Whether the stream is compatible with other sets of standard.
    """

    dv_level: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dvLevel"), pydantic.Field(alias="dvLevel")
    ] = None
    dv_profile: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dvProfile"), pydantic.Field(alias="dvProfile")
    ] = None
    dv_version_major: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dvVersionMajor"),
        pydantic.Field(
            alias="dvVersionMajor",
            description="Specifies the major version number of the Dolby Vision specification that the stream complies with.",
        ),
    ] = None
    """
    Specifies the major version number of the Dolby Vision specification that the stream complies with.
    """

    dv_version_minor: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dvVersionMinor"),
        pydantic.Field(
            alias="dvVersionMinor",
            description="Specifies the minor version number of the Dolby Vision specification that the stream complies with.",
        ),
    ] = None
    """
    Specifies the minor version number of the Dolby Vision specification that the stream complies with.
    """

    el_present_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="elPresentFlag"),
        pydantic.Field(alias="elPresentFlag", description="If a track contains the enhancement layer substream."),
    ] = None
    """
    If a track contains the enhancement layer substream.
    """

    fourcc_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fourccTag"),
        pydantic.Field(
            alias="fourccTag", description="dvhe, dvh1, dvav, dva1: https://screenshot.googleplex.com/ipMGXFqLX9E"
        ),
    ] = None
    """
    dvhe, dvh1, dvav, dva1: https://screenshot.googleplex.com/ipMGXFqLX9E
    """

    rpu_present_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="rpuPresentFlag"),
        pydantic.Field(alias="rpuPresentFlag", description="If a track contains the reference picture unit substream."),
    ] = None
    """
    If a track contains the reference picture unit substream.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
