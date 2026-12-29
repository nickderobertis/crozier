

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JobStartResponse(UniversalBaseModel):
    """
    Schema for job start endpoint response.
    """

    job_id: int = pydantic.Field()
    """
    Job ID
    """

    status: str = pydantic.Field()
    """
    Job status (should be 'running')
    """

    task_ids: typing.List[str] = pydantic.Field()
    """
    List of Celery task IDs dispatched
    """

    total_chunks: int = pydantic.Field()
    """
    Total number of chunks (keywords × engines)
    """

    message: str = pydantic.Field()
    """
    Success message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
