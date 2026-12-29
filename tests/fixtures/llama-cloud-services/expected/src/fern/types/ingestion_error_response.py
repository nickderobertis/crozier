

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_name_mapping import JobNameMapping


class IngestionErrorResponse(UniversalBaseModel):
    job_id: str = pydantic.Field()
    """
    ID of the job that failed.
    """

    message: str = pydantic.Field()
    """
    List of errors that occurred during ingestion.
    """

    step: JobNameMapping = pydantic.Field()
    """
    Name of the job that failed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
