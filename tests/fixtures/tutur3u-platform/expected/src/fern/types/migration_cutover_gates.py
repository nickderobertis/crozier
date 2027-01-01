

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .migration_cutover_gates_counts import MigrationCutoverGatesCounts
from .migration_cutover_gates_gates_item import MigrationCutoverGatesGatesItem
from .route_manifest_summary import RouteManifestSummary


class MigrationCutoverGates(UniversalBaseModel):
    counts: MigrationCutoverGatesCounts
    gates: typing.List[MigrationCutoverGatesGatesItem]
    generated_by: typing_extensions.Annotated[
        str, FieldMetadata(alias="generatedBy"), pydantic.Field(alias="generatedBy")
    ]
    manifest: str
    ok: bool
    summary: RouteManifestSummary

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
