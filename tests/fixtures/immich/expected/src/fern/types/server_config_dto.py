

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerConfigDto(UniversalBaseModel):
    external_domain: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalDomain"),
        pydantic.Field(alias="externalDomain", description="External domain URL"),
    ]
    """
    External domain URL
    """

    is_initialized: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isInitialized"),
        pydantic.Field(alias="isInitialized", description="Whether the server has been initialized"),
    ]
    """
    Whether the server has been initialized
    """

    is_onboarded: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isOnboarded"),
        pydantic.Field(alias="isOnboarded", description="Whether the admin has completed onboarding"),
    ]
    """
    Whether the admin has completed onboarding
    """

    login_page_message: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="loginPageMessage"),
        pydantic.Field(alias="loginPageMessage", description="Login page message"),
    ]
    """
    Login page message
    """

    maintenance_mode: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="maintenanceMode"),
        pydantic.Field(alias="maintenanceMode", description="Whether maintenance mode is active"),
    ]
    """
    Whether maintenance mode is active
    """

    map_dark_style_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="mapDarkStyleUrl"),
        pydantic.Field(alias="mapDarkStyleUrl", description="Map dark style URL"),
    ]
    """
    Map dark style URL
    """

    map_light_style_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="mapLightStyleUrl"),
        pydantic.Field(alias="mapLightStyleUrl", description="Map light style URL"),
    ]
    """
    Map light style URL
    """

    min_faces: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="minFaces"),
        pydantic.Field(alias="minFaces", description="People min faces server default"),
    ]
    """
    People min faces server default
    """

    oauth_account_management_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="oauthAccountManagementUrl"),
        pydantic.Field(alias="oauthAccountManagementUrl", description="OAuth account management URL"),
    ] = None
    """
    OAuth account management URL
    """

    oauth_button_text: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="oauthButtonText"),
        pydantic.Field(alias="oauthButtonText", description="OAuth button text"),
    ]
    """
    OAuth button text
    """

    public_users: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="publicUsers"),
        pydantic.Field(alias="publicUsers", description="Whether public user registration is enabled"),
    ]
    """
    Whether public user registration is enabled
    """

    trash_days: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="trashDays"),
        pydantic.Field(alias="trashDays", description="Number of days before trashed assets are permanently deleted"),
    ]
    """
    Number of days before trashed assets are permanently deleted
    """

    user_delete_delay: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="userDeleteDelay"),
        pydantic.Field(
            alias="userDeleteDelay", description="Delay in days before deleted users are permanently removed"
        ),
    ]
    """
    Delay in days before deleted users are permanently removed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
