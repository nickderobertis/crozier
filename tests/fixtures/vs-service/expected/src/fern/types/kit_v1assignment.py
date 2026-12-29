

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class KitV1Assignment(UniversalBaseModel):
    """
    Assignment definition
    """

    id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    kit_name: typing.Optional[str] = None
    status: typing.Optional[str] = None
    user_game_name: typing.Optional[str] = None
    assigned_at: typing.Optional[GoogleProtobufTimestamp] = None
    delivered_at: typing.Optional[GoogleProtobufTimestamp] = None
    claimed_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
