

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CompanionMetricsScanJobs(UniversalBaseModel):
    active: int
    total: int
    completed: int
    failed: int
    average_duration_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="averageDurationSeconds"), pydantic.Field(alias="averageDurationSeconds")
    ]
    files_discovered: typing_extensions.Annotated[
        int, FieldMetadata(alias="filesDiscovered"), pydantic.Field(alias="filesDiscovered")
    ]
    files_scanned: typing_extensions.Annotated[
        int, FieldMetadata(alias="filesScanned"), pydantic.Field(alias="filesScanned")
    ]
    files_errored: typing_extensions.Annotated[
        int, FieldMetadata(alias="filesErrored"), pydantic.Field(alias="filesErrored")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
