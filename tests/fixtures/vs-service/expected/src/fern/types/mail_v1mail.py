

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp
from .mail_v1attachment import MailV1Attachment
from .mail_v1mail_state import MailV1MailState


class MailV1Mail(UniversalBaseModel):
    """
    Mail is an inbox entry. state is per-player and derived at read.
    """

    id: typing.Optional[str] = None
    recipient: typing.Optional[str] = pydantic.Field(default=None)
    """
    Either a user_id or the literal "broadcast".
    """

    sender: typing.Optional[str] = pydantic.Field(default=None)
    """
    e.g. "admin:{jwt_sub}" or "system:donate".
    """

    title: typing.Optional[str] = None
    body: typing.Optional[str] = None
    attachments: typing.Optional[typing.List[MailV1Attachment]] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None
    expires_at: typing.Optional[GoogleProtobufTimestamp] = pydantic.Field(default=None)
    """
    nil = never expires.
    """

    state: typing.Optional[MailV1MailState] = None
    revoked: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
