

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extract_agent import ExtractAgent
from .file import File
from .status_enum import StatusEnum


class ExtractJob(UniversalBaseModel):
    """
    Schema for an extraction job.
    """

    id: str = pydantic.Field()
    """
    The id of the extraction job
    """

    extraction_agent: ExtractAgent = pydantic.Field()
    """
    The agent that the job was run on.
    """

    status: StatusEnum = pydantic.Field()
    """
    The status of the extraction job
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    The error that occurred during extraction
    """

    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the file that the extract was extracted from
    """

    file: typing.Optional[File] = pydantic.Field(default=None)
    """
    [DEPRECATED] The file that the extract was extracted from
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
