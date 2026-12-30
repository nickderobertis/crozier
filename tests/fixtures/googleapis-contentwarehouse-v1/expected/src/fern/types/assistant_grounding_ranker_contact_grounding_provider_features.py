

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_contact_grounding_provider_features_contact_source import (
    AssistantGroundingRankerContactGroundingProviderFeaturesContactSource,
)
from .assistant_grounding_ranker_contact_grounding_provider_features_matched_name_type import (
    AssistantGroundingRankerContactGroundingProviderFeaturesMatchedNameType,
)
from .assistant_grounding_ranker_contact_grounding_provider_features_recognition_alternate_source import (
    AssistantGroundingRankerContactGroundingProviderFeaturesRecognitionAlternateSource,
)


class AssistantGroundingRankerContactGroundingProviderFeatures(UniversalBaseModel):
    """
    Features to be passed from Contact GP to HGR. Next ID: 13
    """

    concept_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conceptId"),
        pydantic.Field(
            alias="conceptId",
            description='Concept id for relationships in English, e.g. "Mother" for all non-English locales. It\'s only populated for source = RELATIONSHIP.',
        ),
    ] = None
    """
    Concept id for relationships in English, e.g. "Mother" for all non-English locales. It's only populated for source = RELATIONSHIP.
    """

    contact_source: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerContactGroundingProviderFeaturesContactSource],
        FieldMetadata(alias="contactSource"),
        pydantic.Field(alias="contactSource"),
    ] = None
    is_relationship_from_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRelationshipFromAnnotation"),
        pydantic.Field(
            alias="isRelationshipFromAnnotation",
            description="Whether the query is a relationship query based on the annotation source.",
        ),
    ] = None
    """
    Whether the query is a relationship query based on the annotation source.
    """

    is_relationship_from_source: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRelationshipFromSource"),
        pydantic.Field(
            alias="isRelationshipFromSource",
            description="Whether the contact has relationship in the contact metadata.",
        ),
    ] = None
    """
    Whether the contact has relationship in the contact metadata.
    """

    is_single_candidate: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSingleCandidate"),
        pydantic.Field(alias="isSingleCandidate", description="Whether only populates a single candidate."),
    ] = None
    """
    Whether only populates a single candidate.
    """

    is_starred: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isStarred"),
        pydantic.Field(alias="isStarred", description="Whether the contact is starred contact."),
    ] = None
    """
    Whether the contact is starred contact.
    """

    matched_name_type: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerContactGroundingProviderFeaturesMatchedNameType],
        FieldMetadata(alias="matchedNameType"),
        pydantic.Field(alias="matchedNameType"),
    ] = None
    num_alternate_name_from_fuzzy_contact_match: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numAlternateNameFromFuzzyContactMatch"),
        pydantic.Field(
            alias="numAlternateNameFromFuzzyContactMatch",
            description="Number of alternate contact names from fuzzy contact match. (Not suggest using it since it can change due to retrieval iteration)",
        ),
    ] = None
    """
    Number of alternate contact names from fuzzy contact match. (Not suggest using it since it can change due to retrieval iteration)
    """

    num_alternate_names_from_s3: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numAlternateNamesFromS3"),
        pydantic.Field(
            alias="numAlternateNamesFromS3",
            description="Number of alternate contact names from S3_HYPOTHESES. (Not suggest using it since it can change due to retrieval iteration)",
        ),
    ] = None
    """
    Number of alternate contact names from S3_HYPOTHESES. (Not suggest using it since it can change due to retrieval iteration)
    """

    num_alternative_names_from_interpretation: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numAlternativeNamesFromInterpretation"),
        pydantic.Field(
            alias="numAlternativeNamesFromInterpretation",
            description="Number of alternate contact names from interpretation. (Not suggest using it since it can change due to retrieval iteration)",
        ),
    ] = None
    """
    Number of alternate contact names from interpretation. (Not suggest using it since it can change due to retrieval iteration)
    """

    num_candidates: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numCandidates"),
        pydantic.Field(
            alias="numCandidates",
            description="Number of contacts populated by the contact Grounding Provider. (Not suggest using it since it can change due to retrieval iteration)",
        ),
    ] = None
    """
    Number of contacts populated by the contact Grounding Provider. (Not suggest using it since it can change due to retrieval iteration)
    """

    recognition_alternate_source: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerContactGroundingProviderFeaturesRecognitionAlternateSource],
        FieldMetadata(alias="recognitionAlternateSource"),
        pydantic.Field(alias="recognitionAlternateSource"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
