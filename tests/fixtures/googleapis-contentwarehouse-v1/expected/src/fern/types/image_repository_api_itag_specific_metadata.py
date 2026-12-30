

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_api_itag_specific_metadata_genus import ImageRepositoryApiItagSpecificMetadataGenus
from .image_repository_api_itag_specific_metadata_state import ImageRepositoryApiItagSpecificMetadataState
from .image_repository_api_xtag_list import ImageRepositoryApiXtagList
from .video_assets_venom_video_id import VideoAssetsVenomVideoId


class ImageRepositoryApiItagSpecificMetadata(UniversalBaseModel):
    """
    The metadata returned with each transcode. Next available field: 9
    """

    expiration_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestampSec"),
        pydantic.Field(
            alias="expirationTimestampSec",
            description="Timestamp (measured in seconds since epoch) after which Amarna will delete the serving transcode.",
        ),
    ] = None
    """
    Timestamp (measured in seconds since epoch) after which Amarna will delete the serving transcode.
    """

    genus: typing.Optional[ImageRepositoryApiItagSpecificMetadataGenus] = pydantic.Field(default=None)
    """
    The Venom Genus that this transcode was produced for.
    """

    state: typing.Optional[ImageRepositoryApiItagSpecificMetadataState] = pydantic.Field(default=None)
    """
    Indicates the state in Venom for this transcode type.
    """

    transcode_itag: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transcodeItag"),
        pydantic.Field(alias="transcodeItag", description="transcode type which are available for the video."),
    ] = None
    """
    transcode type which are available for the video.
    """

    video_id: typing_extensions.Annotated[
        typing.Optional[VideoAssetsVenomVideoId],
        FieldMetadata(alias="videoId"),
        pydantic.Field(alias="videoId", description="The Venom ID that this transcode was produced for."),
    ] = None
    """
    The Venom ID that this transcode was produced for.
    """

    xtags_list: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryApiXtagList],
        FieldMetadata(alias="xtagsList"),
        pydantic.Field(
            alias="xtagsList",
            description='Indicates xtags if present. Xtag makes the different transcode. For transcode "MP4_AVCBASE640_AAC/af=sq" (itag 18 with xtag), "af=sq" is the xtag part. This is a different transcode than "MP4_AVCBASE640_AAC" (itag 18).',
        ),
    ] = None
    """
    Indicates xtags if present. Xtag makes the different transcode. For transcode "MP4_AVCBASE640_AAC/af=sq" (itag 18 with xtag), "af=sq" is the xtag part. This is a different transcode than "MP4_AVCBASE640_AAC" (itag 18).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
