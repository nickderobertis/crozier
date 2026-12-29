

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2namespaces_namespace_logs_response_data_item_workflow_status import (
    GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus,
)


class GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow(UniversalBaseModel):
    status: typing.Optional[GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus] = None
    state: typing.Optional[str] = None
    branch: typing.Optional[str] = None
    workflow: typing.Optional[str] = None
    called_as: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="calledAs"), pydantic.Field(alias="calledAs")
    ] = None
    instance: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
