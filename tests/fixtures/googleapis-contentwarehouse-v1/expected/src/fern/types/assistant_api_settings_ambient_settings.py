

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsAmbientSettings(UniversalBaseModel):
    any_user_has_set_personal_photos: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="anyUserHasSetPersonalPhotos"),
        pydantic.Field(
            alias="anyUserHasSetPersonalPhotos",
            description="Whether any user sets personal photos on this device. See go/ambient-setting-in-assistant-design.",
        ),
    ] = None
    """
    Whether any user sets personal photos on this device. See go/ambient-setting-in-assistant-design.
    """

    recent_highlights_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="recentHighlightsEnabled"),
        pydantic.Field(
            alias="recentHighlightsEnabled",
            description='Whether or not the user\'s current selection for their ambient photo frame includes the auto-generated "Recent Highlights" album. This is used to determine which users to display the go/opa-photos-memories-tile. See go/opa-photo-memories-imax-optin for more discussion on why this bit was created.',
        ),
    ] = None
    """
    Whether or not the user's current selection for their ambient photo frame includes the auto-generated "Recent Highlights" album. This is used to determine which users to display the go/opa-photos-memories-tile. See go/opa-photo-memories-imax-optin for more discussion on why this bit was created.
    """

    show_personal_photo_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showPersonalPhotoData"),
        pydantic.Field(
            alias="showPersonalPhotoData",
            description="Whether to enable the personal photo data in the ambient settings: https://screenshot.googleplex.com/Wd4OFkQfOyF See go/opa-photos-ambient-location-date-dd#heading=h.5x4iaouuiett for explanation.",
        ),
    ] = None
    """
    Whether to enable the personal photo data in the ambient settings: https://screenshot.googleplex.com/Wd4OFkQfOyF See go/opa-photos-ambient-location-date-dd#heading=h.5x4iaouuiett for explanation.
    """

    show_personal_photos: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showPersonalPhotos"),
        pydantic.Field(
            alias="showPersonalPhotos",
            description="Whether current user sets personal photos on this device. See go/ambient-setting-in-assistant-design.",
        ),
    ] = None
    """
    Whether current user sets personal photos on this device. See go/ambient-setting-in-assistant-design.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
