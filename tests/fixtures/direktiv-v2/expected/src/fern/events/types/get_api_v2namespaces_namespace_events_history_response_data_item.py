

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2namespaces_namespace_events_history_response_data_item_event import (
    GetApiV2NamespacesNamespaceEventsHistoryResponseDataItemEvent,
)


class GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem(UniversalBaseModel):
    namespace: typing.Optional[str] = None
    namespace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="namespaceID"), pydantic.Field(alias="namespaceID")
    ] = None
    received_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="receivedAt"), pydantic.Field(alias="receivedAt")
    ] = None
    serial_id: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="serialID"), pydantic.Field(alias="serialID")
    ] = None
    event: typing.Optional[GetApiV2NamespacesNamespaceEventsHistoryResponseDataItemEvent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
