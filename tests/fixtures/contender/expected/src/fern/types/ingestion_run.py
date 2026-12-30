

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ingest_run_status import IngestRunStatus
from .ingest_source_type import IngestSourceType


class IngestionRun(UniversalBaseModel):
    """
    One ingestion of one document. `failureKind`/`failureReason` are set when a run ends
    `failed`, so a recovered/listed run is self-describing (refusal vs truncation vs down).
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    failure_kind: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="failureKind"), pydantic.Field(alias="failureKind")
    ] = None
    failure_reason: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="failureReason"), pydantic.Field(alias="failureReason")
    ] = None
    filename: typing.Optional[str] = None
    id: str
    source_type: typing_extensions.Annotated[
        IngestSourceType, FieldMetadata(alias="sourceType"), pydantic.Field(alias="sourceType")
    ]
    status: IngestRunStatus
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
