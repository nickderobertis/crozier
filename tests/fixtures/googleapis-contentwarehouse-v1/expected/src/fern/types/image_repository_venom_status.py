

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_venom_status_genus import ImageRepositoryVenomStatusGenus
from .image_repository_venom_status_reason import ImageRepositoryVenomStatusReason
from .image_repository_venom_status_state import ImageRepositoryVenomStatusState
from .image_repository_venom_status_video_venom_setting import ImageRepositoryVenomStatusVideoVenomSetting
from .video_assets_venom_acl import VideoAssetsVenomAcl
from .video_assets_venom_settings import VideoAssetsVenomSettings
from .video_assets_venom_transition import VideoAssetsVenomTransition
from .video_assets_venom_video_id import VideoAssetsVenomVideoId


class ImageRepositoryVenomStatus(UniversalBaseModel):
    acl: typing.Optional[VideoAssetsVenomAcl] = pydantic.Field(default=None)
    """
    Venom ACL of the video. Used to check if other systems, such as Ares, are able to process the video.
    """

    deletion_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deletionTimestampUsec"),
        pydantic.Field(alias="deletionTimestampUsec"),
    ] = None
    genus: typing.Optional[ImageRepositoryVenomStatusGenus] = pydantic.Field(default=None)
    """
    The Genus (Venom's client ID) that this media belongs to.
    """

    insertion_response_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="insertionResponseTimestampUsec"),
        pydantic.Field(
            alias="insertionResponseTimestampUsec",
            description="Time that VideoNotification result was received from Venom.",
        ),
    ] = None
    """
    Time that VideoNotification result was received from Venom.
    """

    insertion_timestamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="insertionTimestampUsec"),
        pydantic.Field(alias="insertionTimestampUsec"),
    ] = None
    last_insertion_attempts_num: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastInsertionAttemptsNum"),
        pydantic.Field(
            alias="lastInsertionAttemptsNum",
            description="Record the attempts num of previous insertion. It's only updated when either the insertion succeeds or fails with reason INSERTION_ATTEMPTS_EXCEEDED, but it's always set so that we can easily construct venom_id with this attempts num for future insertions.",
        ),
    ] = None
    """
    Record the attempts num of previous insertion. It's only updated when either the insertion succeeds or fails with reason INSERTION_ATTEMPTS_EXCEEDED, but it's always set so that we can easily construct venom_id with this attempts num for future insertions.
    """

    reason: typing.Optional[ImageRepositoryVenomStatusReason] = None
    settings: typing.Optional[typing.List[VideoAssetsVenomSettings]] = pydantic.Field(default=None)
    """
    The Settings that were used to customize the Venom request for this media.
    """

    state: typing.Optional[ImageRepositoryVenomStatusState] = None
    transition: typing.Optional[VideoAssetsVenomTransition] = pydantic.Field(default=None)
    """
    Transition contains the Objective and Outcome of the latest Venom run.
    """

    venom_id: typing_extensions.Annotated[
        typing.Optional[VideoAssetsVenomVideoId],
        FieldMetadata(alias="venomId"),
        pydantic.Field(alias="venomId", description="The media's unique identifier within Venom."),
    ] = None
    """
    The media's unique identifier within Venom.
    """

    venom_mutation_generation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="venomMutationGeneration"),
        pydantic.Field(alias="venomMutationGeneration", description="The generation number returned by Venom."),
    ] = None
    """
    The generation number returned by Venom.
    """

    video_venom_setting: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryVenomStatusVideoVenomSetting],
        FieldMetadata(alias="videoVenomSetting"),
        pydantic.Field(
            alias="videoVenomSetting",
            description="This field is not persisted anywhere. It is only used in deletion service for converying the VideoVenomSetting when deleting Venom data.",
        ),
    ] = None
    """
    This field is not persisted anywhere. It is only used in deletion service for converying the VideoVenomSetting when deleting Venom data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
