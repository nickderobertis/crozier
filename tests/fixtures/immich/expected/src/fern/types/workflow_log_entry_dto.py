

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_log_entry_dto_last_step import WorkflowLogEntryDtoLastStep
from .workflow_result import WorkflowResult


class WorkflowLogEntryDto(UniversalBaseModel):
    at: dt.datetime = pydantic.Field()
    """
    Workflow run date/time
    """

    id: str = pydantic.Field()
    """
    Workflow log entry ID
    """

    last_step: typing_extensions.Annotated[
        typing.Optional[WorkflowLogEntryDtoLastStep],
        FieldMetadata(alias="lastStep"),
        pydantic.Field(alias="lastStep", description="Last step ran, if the workflow ended early"),
    ] = None
    """
    Last step ran, if the workflow ended early
    """

    result: WorkflowResult
    trigger_data_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="triggerDataId"),
        pydantic.Field(alias="triggerDataId", description="Workflow trigger data ID"),
    ] = None
    """
    Workflow trigger data ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
