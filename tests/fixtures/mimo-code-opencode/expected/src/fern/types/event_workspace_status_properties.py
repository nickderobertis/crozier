

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_workspace_status_properties_status import EventWorkspaceStatusPropertiesStatus


class EventWorkspaceStatusProperties(UniversalBaseModel):
    workspace_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="workspaceID"), pydantic.Field(alias="workspaceID")
    ]
    status: EventWorkspaceStatusPropertiesStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
