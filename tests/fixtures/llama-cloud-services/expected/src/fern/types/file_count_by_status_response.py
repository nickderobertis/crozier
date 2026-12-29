

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FileCountByStatusResponse(UniversalBaseModel):
    counts: typing.Dict[str, int] = pydantic.Field()
    """
    The counts of files by status
    """

    total_count: int = pydantic.Field()
    """
    The total number of files
    """

    pipeline_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the pipeline that the files belong to
    """

    data_source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the data source that the files belong to
    """

    only_manually_uploaded: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to only count manually uploaded files
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
