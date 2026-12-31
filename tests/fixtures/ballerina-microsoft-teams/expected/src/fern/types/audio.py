

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Audio(UniversalBaseModel):
    has_drm: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasDrm"),
        pydantic.Field(alias="hasDrm", description="Indicates if the file is protected with digital rights management"),
    ] = None
    """
    Indicates if the file is protected with digital rights management
    """

    composers: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the composer of the audio file
    """

    copyright: typing.Optional[str] = pydantic.Field(default=None)
    """
    Copyright information for the audio file
    """

    artist: typing.Optional[str] = pydantic.Field(default=None)
    """
    The performing artist for the audio file
    """

    is_variable_bitrate: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVariableBitrate"),
        pydantic.Field(
            alias="isVariableBitrate", description="Indicates if the file is encoded with a variable bitrate"
        ),
    ] = None
    """
    Indicates if the file is encoded with a variable bitrate
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    The year the audio file was recorded
    """

    album: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the album for this audio file
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    bitrate: typing.Optional[int] = pydantic.Field(default=None)
    """
    Bitrate expressed in kbps
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the audio file
    """

    disc_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="discCount"),
        pydantic.Field(alias="discCount", description="The total number of discs in this album"),
    ] = None
    """
    The total number of discs in this album
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration of the audio file, expressed in milliseconds
    """

    track_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="trackCount"),
        pydantic.Field(
            alias="trackCount", description="The total number of tracks on the original disc for this audio file"
        ),
    ] = None
    """
    The total number of tracks on the original disc for this audio file
    """

    album_artist: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="albumArtist"),
        pydantic.Field(alias="albumArtist", description="The artist named on the album for the audio file"),
    ] = None
    """
    The artist named on the album for the audio file
    """

    genre: typing.Optional[str] = pydantic.Field(default=None)
    """
    The genre of this audio file
    """

    disc: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of the disc this audio file came from
    """

    track: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of the track on the original disc for this audio file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
