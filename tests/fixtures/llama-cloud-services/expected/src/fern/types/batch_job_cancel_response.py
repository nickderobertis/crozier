

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_status import BatchJobStatus


class BatchJobCancelResponse(UniversalBaseModel):
    """
    Response after cancelling a batch job.
    """

    job_id: str = pydantic.Field()
    """
    ID of the cancelled job
    """

    status: BatchJobStatus = pydantic.Field()
    """
    New status (should be 'cancelled')
    """

    processed_items: int = pydantic.Field()
    """
    Number of items processed before cancellation
    """

    message: str = pydantic.Field()
    """
    Confirmation message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
