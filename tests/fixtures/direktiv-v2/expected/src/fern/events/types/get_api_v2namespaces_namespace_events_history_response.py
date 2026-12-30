

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2namespaces_namespace_events_history_response_data_item import (
    GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem,
)
from .get_api_v2namespaces_namespace_events_history_response_meta import (
    GetApiV2NamespacesNamespaceEventsHistoryResponseMeta,
)


class GetApiV2NamespacesNamespaceEventsHistoryResponse(UniversalBaseModel):
    meta: typing.Optional[GetApiV2NamespacesNamespaceEventsHistoryResponseMeta] = None
    data: typing.Optional[typing.List[GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
