

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LoginResponseDto(UniversalBaseModel):
    access_token: typing_extensions.Annotated[
        str, FieldMetadata(alias="accessToken"), pydantic.Field(alias="accessToken", description="Access token")
    ]
    """
    Access token
    """

    is_admin: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isAdmin"), pydantic.Field(alias="isAdmin", description="Is admin user")
    ]
    """
    Is admin user
    """

    is_onboarded: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isOnboarded"), pydantic.Field(alias="isOnboarded", description="Is onboarded")
    ]
    """
    Is onboarded
    """

    name: str = pydantic.Field()
    """
    User name
    """

    profile_image_path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="profileImagePath"),
        pydantic.Field(alias="profileImagePath", description="Profile image path"),
    ]
    """
    Profile image path
    """

    should_change_password: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="shouldChangePassword"),
        pydantic.Field(alias="shouldChangePassword", description="Should change password"),
    ]
    """
    Should change password
    """

    user_email: typing_extensions.Annotated[
        str, FieldMetadata(alias="userEmail"), pydantic.Field(alias="userEmail", description="User email")
    ]
    """
    User email
    """

    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="User ID")
    ]
    """
    User ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
