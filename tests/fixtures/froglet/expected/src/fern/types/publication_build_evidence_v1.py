

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_build_evidence_v1dependency_mode import PublicationBuildEvidenceV1DependencyMode
from .publication_build_evidence_v1schema_version import PublicationBuildEvidenceV1SchemaVersion
from .publication_dependency_component import PublicationDependencyComponent


class PublicationBuildEvidenceV1(UniversalBaseModel):
    schema_version: PublicationBuildEvidenceV1SchemaVersion
    builder: str
    builder_version: str
    source_digest: str
    artifact_digest: str = pydantic.Field()
    """
    Must equal the enclosing revision package_digest.
    """

    dependency_mode: PublicationBuildEvidenceV1DependencyMode
    components: typing.Optional[typing.List[PublicationDependencyComponent]] = pydantic.Field(default=None)
    """
    Sorted and unique; required for locked and empty otherwise.
    """

    hermetic: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
