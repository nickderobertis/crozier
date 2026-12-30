

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mail_v1item_attachment_type import MailV1ItemAttachmentType


class MailV1ItemAttachment(UniversalBaseModel):
    """
    ItemAttachment grants a game item or block. game_code + type identify the
     asset (VintageAPI resolves it); attr_snapshot is a base64 TreeAttribute
     snapshot (empty = plain stack). Validity of game_code is checked at claim by
     VintageAPI, not here.
    """

    game_code: str
    quantity: int
    attr_snapshot: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64 binary TreeAttribute snapshot. Empty = plain stack.
    """

    type: typing.Optional[MailV1ItemAttachmentType] = pydantic.Field(default=None)
    """
    "item" (default) or "block".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
