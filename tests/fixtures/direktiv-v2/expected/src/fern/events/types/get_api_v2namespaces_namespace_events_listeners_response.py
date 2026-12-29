

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2namespaces_namespace_events_listeners_response_data_item import (
    GetApiV2NamespacesNamespaceEventsListenersResponseDataItem,
)
from .get_api_v2namespaces_namespace_events_listeners_response_meta import (
    GetApiV2NamespacesNamespaceEventsListenersResponseMeta,
)


class GetApiV2NamespacesNamespaceEventsListenersResponse(UniversalBaseModel):
    meta: typing.Optional[GetApiV2NamespacesNamespaceEventsListenersResponseMeta] = None
    data: typing.Optional[typing.List[GetApiV2NamespacesNamespaceEventsListenersResponseDataItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
