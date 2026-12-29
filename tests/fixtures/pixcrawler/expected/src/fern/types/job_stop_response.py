

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JobStopResponse(UniversalBaseModel):
    """
    Schema for job stop endpoint response.
    """

    job_id: int = pydantic.Field()
    """
    Job ID
    """

    status: str = pydantic.Field()
    """
    Job status (should be 'cancelled')
    """

    revoked_tasks: int = pydantic.Field()
    """
    Number of tasks revoked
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
