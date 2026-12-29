

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_status_summary_job_statuses import JobStatusSummaryJobStatuses


class JobStatusSummary(UniversalBaseModel):
    group: typing.Optional[str] = None
    job_statuses: typing_extensions.Annotated[
        typing.Optional[JobStatusSummaryJobStatuses],
        FieldMetadata(alias="jobStatuses"),
        pydantic.Field(alias="jobStatuses"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
