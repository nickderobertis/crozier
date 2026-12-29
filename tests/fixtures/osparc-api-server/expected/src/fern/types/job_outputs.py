

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_id import JobId
from .keyword_arguments import KeywordArguments


class JobOutputs(UniversalBaseModel):
    job_id: JobId = pydantic.Field()
    """
    Job that produced this output
    """

    results: KeywordArguments

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
