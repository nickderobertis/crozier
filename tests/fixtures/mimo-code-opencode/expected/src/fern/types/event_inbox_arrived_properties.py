

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventInboxArrivedProperties(UniversalBaseModel):
    receiver_session_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="receiverSessionID"), pydantic.Field(alias="receiverSessionID")
    ]
    receiver_actor_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="receiverActorID"), pydantic.Field(alias="receiverActorID")
    ]
    sender_session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="senderSessionID"), pydantic.Field(alias="senderSessionID")
    ] = None
    sender_actor_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="senderActorID"), pydantic.Field(alias="senderActorID")
    ] = None
    inbox_id: typing_extensions.Annotated[str, FieldMetadata(alias="inboxID"), pydantic.Field(alias="inboxID")]
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
