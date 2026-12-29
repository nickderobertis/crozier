

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_response import BatchJobResponse


class BatchJobStatusResponse(UniversalBaseModel):
    """
    Detailed status response for a batch processing job.
    """

    job: BatchJobResponse
    progress_percentage: float = pydantic.Field()
    """
    Percentage of items processed (0-100)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
