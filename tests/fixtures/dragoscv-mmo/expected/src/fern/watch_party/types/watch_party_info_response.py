

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.party_member import PartyMember
from ...types.party_room_state import PartyRoomState


class WatchPartyInfoResponse(UniversalBaseModel):
    room_id: typing_extensions.Annotated[str, FieldMetadata(alias="roomId"), pydantic.Field(alias="roomId")]
    members: typing.List[PartyMember]
    state: PartyRoomState
    host_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hostId"), pydantic.Field(alias="hostId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
