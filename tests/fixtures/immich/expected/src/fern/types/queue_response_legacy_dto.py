

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .queue_statistics_dto import QueueStatisticsDto
from .queue_status_legacy_dto import QueueStatusLegacyDto


class QueueResponseLegacyDto(UniversalBaseModel):
    job_counts: typing_extensions.Annotated[
        QueueStatisticsDto, FieldMetadata(alias="jobCounts"), pydantic.Field(alias="jobCounts")
    ]
    queue_status: typing_extensions.Annotated[
        QueueStatusLegacyDto, FieldMetadata(alias="queueStatus"), pydantic.Field(alias="queueStatus")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
