

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PerformanceStats(UniversalBaseModel):
    """
    Schema for aggregated performance statistics.
    """

    operation_type: str = pydantic.Field()
    """
    Type of operation
    """

    total_operations: int = pydantic.Field()
    """
    Total number of operations
    """

    successful_operations: int = pydantic.Field()
    """
    Successful operations
    """

    failed_operations: int = pydantic.Field()
    """
    Failed operations
    """

    avg_duration_ms: float = pydantic.Field()
    """
    Average duration in milliseconds
    """

    min_duration_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum duration
    """

    max_duration_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum duration
    """

    total_images_processed: int = pydantic.Field()
    """
    Total images processed
    """

    total_images_succeeded: int = pydantic.Field()
    """
    Total images succeeded
    """

    total_images_failed: int = pydantic.Field()
    """
    Total images failed
    """

    success_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate overall success rate.
    """

    image_success_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate image-level success rate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
