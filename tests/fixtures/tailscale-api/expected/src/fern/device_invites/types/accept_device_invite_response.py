

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .accept_device_invite_response_accepted_by import AcceptDeviceInviteResponseAcceptedBy
from .accept_device_invite_response_device import AcceptDeviceInviteResponseDevice
from .accept_device_invite_response_sharer import AcceptDeviceInviteResponseSharer


class AcceptDeviceInviteResponse(UniversalBaseModel):
    device: typing.Optional[AcceptDeviceInviteResponseDevice] = pydantic.Field(default=None)
    """
    Information about the device being shared.
    """

    sharer: typing.Optional[AcceptDeviceInviteResponseSharer] = pydantic.Field(default=None)
    """
    The user who create the device share invite.
    """

    accepted_by: typing_extensions.Annotated[
        typing.Optional[AcceptDeviceInviteResponseAcceptedBy],
        FieldMetadata(alias="acceptedBy"),
        pydantic.Field(alias="acceptedBy", description="The user accepting the device share invite."),
    ] = None
    """
    The user accepting the device share invite.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
