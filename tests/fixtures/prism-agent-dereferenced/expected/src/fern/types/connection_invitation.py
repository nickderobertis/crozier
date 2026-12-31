

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConnectionInvitation(UniversalBaseModel):
    """
    The invitation for this connection
    """

    id: str = pydantic.Field()
    """
    The unique identifier of the invitation. It should be used as parent thread ID (pthid) for the Connection Request message that follows.
    """

    type: str = pydantic.Field()
    """
    The DIDComm Message Type URI (MTURI) the invitation message complies with.
    """

    from_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="from"),
        pydantic.Field(
            alias="from",
            description="The DID representing the sender to be used by recipients for future interactions.",
        ),
    ]
    """
    The DID representing the sender to be used by recipients for future interactions.
    """

    invitation_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="invitationUrl"),
        pydantic.Field(
            alias="invitationUrl",
            description="The invitation message encoded as a URL. This URL follows the Out of [Band 2.0 protocol](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) and can be used to generate a QR code for example.",
        ),
    ]
    """
    The invitation message encoded as a URL. This URL follows the Out of [Band 2.0 protocol](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) and can be used to generate a QR code for example.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
