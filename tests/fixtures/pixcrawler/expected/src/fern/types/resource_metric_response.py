

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResourceMetricResponse(UniversalBaseModel):
    """
    Schema for resource metric responses.
    """

    id: str = pydantic.Field()
    """
    Metric ID
    """

    job_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Crawl job ID
    """

    metric_type: str = pydantic.Field()
    """
    Type of resource metric
    """

    timestamp: dt.datetime = pydantic.Field()
    """
    Measurement timestamp
    """

    value: str = pydantic.Field()
    """
    Metric value
    """

    unit: str = pydantic.Field()
    """
    Measurement unit
    """

    hostname: typing.Optional[str] = pydantic.Field(default=None)
    """
    Server/worker hostname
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
