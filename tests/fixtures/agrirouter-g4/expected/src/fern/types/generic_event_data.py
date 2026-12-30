

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payload_uri import PayloadUri
from .tenant_endpoint_info import TenantEndpointInfo
from .tenant_info import TenantInfo


class GenericEventData_MessageReceived(UniversalBaseModel):
    event_type: typing.Literal["MESSAGE_RECEIVED"] = "MESSAGE_RECEIVED"
    id: str
    app_message_id: str
    message_type: str
    sent_at: dt.datetime
    received_at: typing.Optional[dt.datetime] = None
    payload: typing.Optional[str] = None
    payload_uri: typing.Optional[PayloadUri] = None
    receiving_endpoint_id: str
    sending_endpoint_id: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    tenant_id: typing.Optional[str] = None
    teamset_context_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenericEventData_FileReceived(UniversalBaseModel):
    event_type: typing.Literal["FILE_RECEIVED"] = "FILE_RECEIVED"
    payload_uri: typing.Optional[PayloadUri] = None
    payload: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    receiving_endpoint_id: str
    sending_endpoint_id: typing.Optional[str] = None
    sent_at: typing.Optional[dt.datetime] = None
    message_type: str
    size: int
    message_ids: typing.List[str]
    tenant_id: typing.Optional[str] = None
    teamset_context_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenericEventData_EndpointDeleted(UniversalBaseModel):
    event_type: typing.Literal["ENDPOINT_DELETED"] = "ENDPOINT_DELETED"
    id: str
    external_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenericEventData_EndpointsListChanged(UniversalBaseModel):
    event_type: typing.Literal["ENDPOINTS_LIST_CHANGED"] = "ENDPOINTS_LIST_CHANGED"
    tenant_id: str
    endpoints: typing.List[TenantEndpointInfo]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenericEventData_AuthorizationAdded(UniversalBaseModel):
    event_type: typing.Literal["AUTHORIZATION_ADDED"] = "AUTHORIZATION_ADDED"
    tenant: TenantInfo
    scope: str
    state: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenericEventData_AuthorizationRevoked(UniversalBaseModel):
    event_type: typing.Literal["AUTHORIZATION_REVOKED"] = "AUTHORIZATION_REVOKED"
    tenant_id: str
    scope: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GenericEventData = typing_extensions.Annotated[
    typing.Union[
        GenericEventData_MessageReceived,
        GenericEventData_FileReceived,
        GenericEventData_EndpointDeleted,
        GenericEventData_EndpointsListChanged,
        GenericEventData_AuthorizationAdded,
        GenericEventData_AuthorizationRevoked,
    ],
    pydantic.Field(discriminator="event_type"),
]
