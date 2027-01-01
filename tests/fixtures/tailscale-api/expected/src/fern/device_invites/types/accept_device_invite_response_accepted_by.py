

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class AcceptDeviceInviteResponseAcceptedBy(UniversalBaseModel):
    """
    The user accepting the device share invite.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the user who accepted the share invite.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The display name of the user who accepted the share invite."),
    ] = None
    """
    The display name of the user who accepted the share invite.
    """

    login_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="loginName"),
        pydantic.Field(alias="loginName", description="The email address of the user who accepted the share invite."),
    ] = None
    """
    The email address of the user who accepted the share invite.
    """

    profile_pic_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profilePicURL"),
        pydantic.Field(
            alias="profilePicURL", description="The profile pic URL for the user who accepted the share invite."
        ),
    ] = None
    """
    The profile pic URL for the user who accepted the share invite.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
