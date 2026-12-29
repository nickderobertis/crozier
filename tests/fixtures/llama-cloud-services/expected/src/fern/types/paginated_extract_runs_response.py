

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extract_run import ExtractRun


class PaginatedExtractRunsResponse(UniversalBaseModel):
    """
    Schema for paginated extraction runs response.
    """

    items: typing.List[ExtractRun] = pydantic.Field()
    """
    The list of extraction runs
    """

    total: int = pydantic.Field()
    """
    The total number of extraction runs
    """

    skip: int = pydantic.Field()
    """
    The number of extraction runs skipped
    """

    limit: int = pydantic.Field()
    """
    The maximum number of extraction runs returned
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
