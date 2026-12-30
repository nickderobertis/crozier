

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MetricsMetadata(UniversalBaseModel):
    granularity: typing.Optional[str] = pydantic.Field(default=None)
    """
    The granularity used for time bucketing. Absent when none was specified.
    """

    query_time_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Query execution time in milliseconds.
    """

    row_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of data points returned.
    """

    row_limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of rows the query will return.
    """

    truncated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the results were truncated due to hitting the row limit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
