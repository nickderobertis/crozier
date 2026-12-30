

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp
from .kitdef_v1kit_item import KitdefV1KitItem


class KitdefV1KitDef(UniversalBaseModel):
    """
    KitDef is a captured kit: game-owned content plus vsservice-owned title.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique upsert key, written by the game.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name, written by RenameKit.
    """

    items: typing.Optional[typing.List[KitdefV1KitItem]] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None
    updated_at: typing.Optional[GoogleProtobufTimestamp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
