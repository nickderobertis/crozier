

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bulk_runner_status_initiator import BulkRunnerStatusInitiator
from .bulk_runner_status_summary import BulkRunnerStatusSummary


class BulkRunnerStatus(UniversalBaseModel):
    running: bool
    initiator: typing.Optional[BulkRunnerStatusInitiator] = None
    current_app_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currentAppName"), pydantic.Field(alias="currentAppName")
    ] = None
    run_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="runId"), pydantic.Field(alias="runId")
    ] = None
    summary: typing.Optional[BulkRunnerStatusSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
