

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .disc_facts import DiscFacts
from .episode_facts import EpisodeFacts
from .external_identity import ExternalIdentity
from .media_facts import MediaFacts
from .naming_facts import NamingFacts
from .preparation_compatibility import PreparationCompatibility
from .prepared_generation import PreparedGeneration
from .release_assessments import ReleaseAssessments
from .source_manifest import SourceManifest
from .source_scoped_metadata import SourceScopedMetadata


class PreparedRelease(UniversalBaseModel):
    assessments: typing_extensions.Annotated[
        ReleaseAssessments, FieldMetadata(alias="Assessments"), pydantic.Field(alias="Assessments")
    ]
    compatibility: typing_extensions.Annotated[
        PreparationCompatibility, FieldMetadata(alias="Compatibility"), pydantic.Field(alias="Compatibility")
    ]
    disc: typing_extensions.Annotated[DiscFacts, FieldMetadata(alias="Disc"), pydantic.Field(alias="Disc")]
    episode: typing_extensions.Annotated[EpisodeFacts, FieldMetadata(alias="Episode"), pydantic.Field(alias="Episode")]
    generation: typing_extensions.Annotated[
        PreparedGeneration, FieldMetadata(alias="Generation"), pydantic.Field(alias="Generation")
    ]
    identity: typing_extensions.Annotated[
        ExternalIdentity, FieldMetadata(alias="Identity"), pydantic.Field(alias="Identity")
    ]
    media: typing_extensions.Annotated[MediaFacts, FieldMetadata(alias="Media"), pydantic.Field(alias="Media")]
    naming: typing_extensions.Annotated[NamingFacts, FieldMetadata(alias="Naming"), pydantic.Field(alias="Naming")]
    prepared_at: typing_extensions.Annotated[str, FieldMetadata(alias="PreparedAt"), pydantic.Field(alias="PreparedAt")]
    provider_metadata: typing_extensions.Annotated[
        SourceScopedMetadata, FieldMetadata(alias="ProviderMetadata"), pydantic.Field(alias="ProviderMetadata")
    ]
    source: typing_extensions.Annotated[SourceManifest, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
