

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_metadata import JobMetadata


class BatchGetJobMetadataResponse(UniversalBaseModel):
    items: typing.List[JobMetadata] = pydantic.Field()
    """
    List of job metadata results
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
