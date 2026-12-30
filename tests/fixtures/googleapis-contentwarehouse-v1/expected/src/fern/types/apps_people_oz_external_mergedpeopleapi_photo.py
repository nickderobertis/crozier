

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_photo_photo_storage_id import (
    AppsPeopleOzExternalMergedpeopleapiPhotoPhotoStorageId,
)
from .social_graph_api_proto_decoration_overlay import SocialGraphApiProtoDecorationOverlay
from .social_graph_api_proto_image_reference import SocialGraphApiProtoImageReference


class AppsPeopleOzExternalMergedpeopleapiPhoto(UniversalBaseModel):
    decoration: typing.Optional[typing.List[SocialGraphApiProtoDecorationOverlay]] = pydantic.Field(default=None)
    """
    Read-only. Use UpdatePersonPhoto to change photo decorations. If this photo is decorated, this field contains information about its decorations. For now, this will contain at most one entry.
    """

    emoji_avatar_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="emojiAvatarUrl"),
        pydantic.Field(
            alias="emojiAvatarUrl",
            description="URL of an emoji avatar as an image. See go/emoji-cdn. PeopleAPI will return the SVG format so that it can be scaled client side and so that the images will not be animated. All clients that use this field must also have fall-back handling for using the `Photo.url` field if this is empty. When we have FIFE-compatible emoji-image URLs we will drop this field and return the Photo.url instead. Clients that have their own go/emoji-rendering integration may prefer to render the emoji-avatar from `Photo.glyph` field using their rendering system so that the emoji version/style match the rest of the application. For further background, see go/chatroom-avatar-as-roster-metadata. This field will only be populated if all of: - The PersonFieldMetadata `container_type` for the Photo is NAMED_CHAT_ROOM - The chat room has an emoji type avatar image set",
        ),
    ] = None
    """
    URL of an emoji avatar as an image. See go/emoji-cdn. PeopleAPI will return the SVG format so that it can be scaled client side and so that the images will not be animated. All clients that use this field must also have fall-back handling for using the `Photo.url` field if this is empty. When we have FIFE-compatible emoji-image URLs we will drop this field and return the Photo.url instead. Clients that have their own go/emoji-rendering integration may prefer to render the emoji-avatar from `Photo.glyph` field using their rendering system so that the emoji version/style match the rest of the application. For further background, see go/chatroom-avatar-as-roster-metadata. This field will only be populated if all of: - The PersonFieldMetadata `container_type` for the Photo is NAMED_CHAT_ROOM - The chat room has an emoji type avatar image set
    """

    glyph: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unicode emoji representation of the chat room emoji avatar. This can be used by clients that use go/emoji-rendering directly so that they can present this with the same version/style as the rest of their application. This value may also be useful to clients as alt-text for the image. This field will only be populated if all of: - The PersonFieldMetadata `container_type` for the Photo is NAMED_CHAT_ROOM - The chat room has an emoji type avatar image set
    """

    html_attribution: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="htmlAttribution"),
        pydantic.Field(
            alias="htmlAttribution",
            description="A set of HTML data provider attributions that must be shown with the result. Supported for PLACES photos only. See: go/understanding-places-api-attribution-requirements",
        ),
    ] = None
    """
    A set of HTML data provider attributions that must be shown with the result. Supported for PLACES photos only. See: go/understanding-places-api-attribution-requirements
    """

    is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefault"),
        pydantic.Field(
            alias="isDefault",
            description="True when the photo is synthetic or generated (i.e. a monogram or default photo), false when the person has a custom photo.",
        ),
    ] = None
    """
    True when the photo is synthetic or generated (i.e. a monogram or default photo), false when the person has a custom photo.
    """

    is_monogram: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMonogram"),
        pydantic.Field(
            alias="isMonogram",
            description="Indicates if the photo is a monogram avatar. Combined with is_default, the type of photo can be determined by: is_default=true, is_monogram=true: Default monogram avatar. is_default=true, is_monogram=false: Default silhouette avatar. is_default=false: Custom photo. is_monogram is irrelevant in this case.",
        ),
    ] = None
    """
    Indicates if the photo is a monogram avatar. Combined with is_default, the type of photo can be determined by: is_default=true, is_monogram=true: Default monogram avatar. is_default=true, is_monogram=false: Default silhouette avatar. is_default=false: Custom photo. is_monogram is irrelevant in this case.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    monogram_background: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="monogramBackground"),
        pydantic.Field(
            alias="monogramBackground",
            description='When is_monogram=true, this is the background color of the monogram photo as a hex RGB formatted string "RRGGBB".',
        ),
    ] = None
    """
    When is_monogram=true, this is the background color of the monogram photo as a hex RGB formatted string "RRGGBB".
    """

    original_photo: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoImageReference],
        FieldMetadata(alias="originalPhoto"),
        pydantic.Field(
            alias="originalPhoto",
            description='Read-only. A reference to the original, undecorated profile photo in storage. This field is not stored. It is populated by a live read to /SocialGraphImageService.GetActiveProfilePhoto. This field is only returned when "person.photo.original_photo" is specified in the request mask.',
        ),
    ] = None
    """
    Read-only. A reference to the original, undecorated profile photo in storage. This field is not stored. It is populated by a live read to /SocialGraphImageService.GetActiveProfilePhoto. This field is only returned when "person.photo.original_photo" is specified in the request mask.
    """

    photo_id: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPhotoPhotoStorageId],
        FieldMetadata(alias="photoId"),
        pydantic.Field(
            alias="photoId",
            description="For writes only. Indicates photo content for person photo-field update. Currently only used for profile-photo updates (not contact photos yet).",
        ),
    ] = None
    """
    For writes only. Indicates photo content for person photo-field update. Currently only used for profile-photo updates (not contact photos yet).
    """

    photo_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoToken"),
        pydantic.Field(
            alias="photoToken",
            description="Most clients don't need to worry about this field and should just use the `url` to fetch the photo. See go/phototoken-migration-plan for some more context about this field. If you think you want to use this please talk with people-api-eng@ first.",
        ),
    ] = None
    """
    Most clients don't need to worry about this field and should just use the `url` to fetch the photo. See go/phototoken-migration-plan for some more context about this field. If you think you want to use this please talk with people-api-eng@ first.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    See go/people-api-concepts/photos for info on the different representations of URLs.
    """

    viewer_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="viewerUrl"),
        pydantic.Field(
            alias="viewerUrl",
            description="A URL for a UI to view the photo in its original context. For example, for a place photo, this is the url of a Google Maps page displaying the photo. Supported for place photos only.",
        ),
    ] = None
    """
    A URL for a UI to view the photo in its original context. For example, for a place photo, this is the url of a Google Maps page displaying the photo. Supported for place photos only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
