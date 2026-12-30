

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessingMetricResponse(UniversalBaseModel):
    """
    Schema for processing metric responses.
    """

    id: str = pydantic.Field()
    """
    Metric ID
    """

    job_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Crawl job ID
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User ID
    """

    operation_type: str = pydantic.Field()
    """
    Type of operation
    """

    started_at: dt.datetime = pydantic.Field()
    """
    Operation start timestamp
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Operation completion timestamp
    """

    duration_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration in milliseconds
    """

    status: str = pydantic.Field()
    """
    Operation status
    """

    images_processed: int = pydantic.Field()
    """
    Images processed count
    """

    images_succeeded: int = pydantic.Field()
    """
    Images succeeded count
    """

    images_failed: int = pydantic.Field()
    """
    Images failed count
    """

    error_details: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Error information
    """

    metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="metadata_"),
        pydantic.Field(alias="metadata_", description="Additional metadata"),
    ] = None
    """
    Additional metadata
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    success_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate success rate percentage.
    """

    failure_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate failure rate percentage.
    """

    avg_processing_time_ms: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate average processing time per image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
