

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mdvc_metadata_per_vertical import RepositoryWebrefMdvcMetadataPerVertical


class RepositoryWebrefMdvcMetadata(UniversalBaseModel):
    """
    Metadata about MDVC (go/mdvc). Next available tag: 18.
    """

    dimension: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Undergoing migration into the PerVertical message. Avoid using it. Concept ids of MDVC dimensions of this concept.
    """

    expanded_output_concept_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="expandedOutputConceptId"),
        pydantic.Field(
            alias="expandedOutputConceptId",
            description="Undergoing migration into the PerVertical message. Avoid using it. List of encoded mids to be expanded in WebRef/QRef output whenever this entity gets annotated. Will be populated in the annotators once static data is deprecated. b/78866814.",
        ),
    ] = None
    """
    Undergoing migration into the PerVertical message. Avoid using it. List of encoded mids to be expanded in WebRef/QRef output whenever this entity gets annotated. Will be populated in the annotators once static data is deprecated. b/78866814.
    """

    generalization: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Undergoing migration into the PerVertical message. Avoid using it. Concept ids of MDVC generalizations of this concept.
    """

    is_synthetic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSynthetic"),
        pydantic.Field(
            alias="isSynthetic", description="True iff the topic is synthetically created during by MDVC extraction."
        ),
    ] = None
    """
    True iff the topic is synthetically created during by MDVC extraction.
    """

    per_vertical: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMdvcMetadataPerVertical]],
        FieldMetadata(alias="perVertical"),
        pydantic.Field(alias="perVertical", description="Data, specific to particular verticals."),
    ] = None
    """
    Data, specific to particular verticals.
    """

    resolution_priority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="resolutionPriority"),
        pydantic.Field(
            alias="resolutionPriority",
            description="Undergoing migration into the PerVertical message. Avoid using it. Resolution priority for this entity. In case a query has many possible resolutions, only the ones with the highest resolution priority are annotated.",
        ),
    ] = None
    """
    Undergoing migration into the PerVertical message. Avoid using it. Resolution priority for this entity. In case a query has many possible resolutions, only the ones with the highest resolution priority are annotated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
