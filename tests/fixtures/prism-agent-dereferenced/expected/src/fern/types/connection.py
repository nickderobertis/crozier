

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection_invitation import ConnectionInvitation
from .connection_role import ConnectionRole
from .connection_state import ConnectionState


class Connection(UniversalBaseModel):
    connection_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="connectionId"),
        pydantic.Field(alias="connectionId", description="The unique identifier of the connection."),
    ]
    """
    The unique identifier of the connection.
    """

    thid: str = pydantic.Field()
    """
    The unique identifier of the thread this connection record belongs to. The value will identical on both sides of the connection (inviter and invitee)
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable alias for the connection.
    """

    my_did: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="myDid"),
        pydantic.Field(
            alias="myDid", description="The DID representing me as the inviter or invitee in this specific connection."
        ),
    ] = None
    """
    The DID representing me as the inviter or invitee in this specific connection.
    """

    their_did: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="theirDid"),
        pydantic.Field(
            alias="theirDid",
            description="The DID representing the other peer as the an inviter or invitee in this specific connection.",
        ),
    ] = None
    """
    The DID representing the other peer as the an inviter or invitee in this specific connection.
    """

    role: ConnectionRole = pydantic.Field()
    """
    The role played by the Prism agent in the connection flow.
    """

    state: ConnectionState = pydantic.Field()
    """
    The current state of the connection protocol execution.
    """

    invitation: ConnectionInvitation
    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time the connection record was created."),
    ]
    """
    The date and time the connection record was created.
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="The date and time the connection record was last updated."),
    ] = None
    """
    The date and time the connection record was last updated.
    """

    self_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="self"),
        pydantic.Field(alias="self", description="The reference to the connection resource."),
    ]
    """
    The reference to the connection resource.
    """

    kind: str = pydantic.Field()
    """
    The type of object returned. In this case a `Connection`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
