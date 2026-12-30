

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_id import JobId


class Job(UniversalBaseModel):
    id: JobId
    name: str
    inputs_checksum: str = pydantic.Field()
    """
    Input's checksum
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Job creation timestamp
    """

    runner_name: str = pydantic.Field()
    """
    Runner that executes job
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to get this resource (self)
    """

    runner_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the solver's job (parent collection)
    """

    outputs_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the job outputs (sub-collection)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
