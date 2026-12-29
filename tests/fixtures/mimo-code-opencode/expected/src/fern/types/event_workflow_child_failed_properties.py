

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_workflow_child_failed_properties_status import EventWorkflowChildFailedPropertiesStatus


class EventWorkflowChildFailedProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    run_id: typing_extensions.Annotated[str, FieldMetadata(alias="runID"), pydantic.Field(alias="runID")]
    child_run_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="childRunID"), pydantic.Field(alias="childRunID")
    ]
    name: str
    status: EventWorkflowChildFailedPropertiesStatus
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
