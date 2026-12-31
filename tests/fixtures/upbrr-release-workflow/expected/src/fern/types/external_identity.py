

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .canonical_category import CanonicalCategory
from .identity_conflict_status import IdentityConflictStatus
from .identity_dependency_set import IdentityDependencySet
from .identity_override_state import IdentityOverrideState
from .identity_provenance_set import IdentityProvenanceSet
from .identity_resolution_key import IdentityResolutionKey
from .prepared_generation import PreparedGeneration


class ExternalIdentity(UniversalBaseModel):
    category: typing_extensions.Annotated[
        CanonicalCategory, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")
    ]
    conflict: typing_extensions.Annotated[
        IdentityConflictStatus, FieldMetadata(alias="Conflict"), pydantic.Field(alias="Conflict")
    ]
    dependencies: typing_extensions.Annotated[
        IdentityDependencySet, FieldMetadata(alias="Dependencies"), pydantic.Field(alias="Dependencies")
    ]
    generation: typing_extensions.Annotated[
        PreparedGeneration, FieldMetadata(alias="Generation"), pydantic.Field(alias="Generation")
    ]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    malid: typing_extensions.Annotated[int, FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")]
    overrides: typing_extensions.Annotated[
        IdentityOverrideState, FieldMetadata(alias="Overrides"), pydantic.Field(alias="Overrides")
    ]
    provenance: typing_extensions.Annotated[
        IdentityProvenanceSet, FieldMetadata(alias="Provenance"), pydantic.Field(alias="Provenance")
    ]
    resolution: typing_extensions.Annotated[
        IdentityResolutionKey, FieldMetadata(alias="Resolution"), pydantic.Field(alias="Resolution")
    ]
    resolved_at: typing_extensions.Annotated[str, FieldMetadata(alias="ResolvedAt"), pydantic.Field(alias="ResolvedAt")]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]
    tmdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TMDBID"), pydantic.Field(alias="TMDBID")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    t_vmaze_id: typing_extensions.Annotated[int, FieldMetadata(alias="TVmazeID"), pydantic.Field(alias="TVmazeID")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
