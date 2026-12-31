

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Action_Email(UniversalBaseModel):
    kind: typing.Literal["email"] = "email"
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    name: str
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    addresses: typing.Optional[typing.List[str]] = None
    body: typing.Optional[str] = None
    body_plain_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bodyPlainText"), pydantic.Field(alias="bodyPlainText")
    ] = None
    from_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromName"), pydantic.Field(alias="fromName")
    ] = None
    members: typing.Optional[typing.List[str]] = None
    subject: typing.Optional[str] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Action_Webhook(UniversalBaseModel):
    kind: typing.Literal["webhook"] = "webhook"
    webhook_url: typing_extensions.Annotated[str, FieldMetadata(alias="webhookUrl"), pydantic.Field(alias="webhookUrl")]
    webhook_payload: typing_extensions.Annotated[
        str, FieldMetadata(alias="webhookPayload"), pydantic.Field(alias="webhookPayload")
    ]
    title: typing.Optional[str] = None
    webhook_headers: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.List[str]]],
        FieldMetadata(alias="webhookHeaders"),
        pydantic.Field(alias="webhookHeaders"),
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    name: str
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Action = typing_extensions.Annotated[typing.Union[Action_Email, Action_Webhook], pydantic.Field(discriminator="kind")]
