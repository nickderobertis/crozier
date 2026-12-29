

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pipeline_file import PipelineFile


class PaginatedListPipelineFilesResponse(UniversalBaseModel):
    files: typing.List[PipelineFile] = pydantic.Field()
    """
    The files to list
    """

    limit: int = pydantic.Field()
    """
    The limit of the files
    """

    offset: int = pydantic.Field()
    """
    The offset of the files
    """

    total_count: int = pydantic.Field()
    """
    The total number of files
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
