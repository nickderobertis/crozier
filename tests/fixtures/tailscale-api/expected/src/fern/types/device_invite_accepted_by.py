

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceInviteAcceptedBy(UniversalBaseModel):
    """
    Set when the invite has been accepted.
    It holds information about the user who accepted the share invite.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the user who accepted the share invite.
    """

    login_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="loginName"),
        pydantic.Field(alias="loginName", description="The login name of the user who accepted the share invite."),
    ] = None
    """
    The login name of the user who accepted the share invite.
    """

    profile_pic_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profilePicUrl"),
        pydantic.Field(
            alias="profilePicUrl", description="The profile pic URL for the user who accepted the share invite."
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
