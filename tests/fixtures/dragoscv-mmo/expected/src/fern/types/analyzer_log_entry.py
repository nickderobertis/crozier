

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyzer_log_entry_level import AnalyzerLogEntryLevel


class AnalyzerLogEntry(UniversalBaseModel):
    seq: int
    ts: float
    level: AnalyzerLogEntryLevel
    message: str
    job_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobId"), pydantic.Field(alias="jobId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
