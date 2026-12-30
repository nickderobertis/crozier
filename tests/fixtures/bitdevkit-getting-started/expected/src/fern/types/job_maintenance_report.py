

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JobMaintenanceReport(UniversalBaseModel):
    operation: typing.Optional[str] = None
    dry_run: typing_extensions.Annotated[bool, FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")]
    matched_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="matchedCount"), pydantic.Field(alias="matchedCount")
    ]
    processed_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="processedCount"), pydantic.Field(alias="processedCount")
    ]
    remaining_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="remainingCount"), pydantic.Field(alias="remainingCount")
    ]
    affected_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="affectedIds"), pydantic.Field(alias="affectedIds")
    ] = None
    diagnostics: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
