

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2namespaces_namespace_logs_response_data_item_activity import (
    GetApiV2NamespacesNamespaceLogsResponseDataItemActivity,
)
from .get_api_v2namespaces_namespace_logs_response_data_item_level import (
    GetApiV2NamespacesNamespaceLogsResponseDataItemLevel,
)
from .get_api_v2namespaces_namespace_logs_response_data_item_route import (
    GetApiV2NamespacesNamespaceLogsResponseDataItemRoute,
)
from .get_api_v2namespaces_namespace_logs_response_data_item_workflow import (
    GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow,
)


class GetApiV2NamespacesNamespaceLogsResponseDataItem(UniversalBaseModel):
    time: typing.Optional[str] = None
    level: typing.Optional[GetApiV2NamespacesNamespaceLogsResponseDataItemLevel] = None
    msg: typing.Optional[str] = None
    id: typing.Optional[str] = None
    trace: typing.Optional[str] = None
    span: typing.Optional[str] = None
    namespace: typing.Optional[str] = None
    error: typing.Optional[typing.Dict[str, typing.Any]] = None
    workflow: typing.Optional[GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow] = None
    activity: typing.Optional[GetApiV2NamespacesNamespaceLogsResponseDataItemActivity] = None
    route: typing.Optional[GetApiV2NamespacesNamespaceLogsResponseDataItemRoute] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
