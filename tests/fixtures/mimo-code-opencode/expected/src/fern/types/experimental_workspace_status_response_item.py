

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .experimental_workspace_status_response_item_status import ExperimentalWorkspaceStatusResponseItemStatus


class ExperimentalWorkspaceStatusResponseItem(UniversalBaseModel):
    workspace_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="workspaceID"), pydantic.Field(alias="workspaceID")
    ]
    status: ExperimentalWorkspaceStatusResponseItemStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
