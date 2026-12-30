

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityFringeFringeQueryPriorPerDocData(UniversalBaseModel):
    """
    PerDocData for fringe-query-prior (built into the shards for eventual consumption at Fringe classification time). Not stored in DocJoins. NEXT ID: 13
    """

    encoded_calibrated_fringe_site_prior_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedCalibratedFringeSitePriorScore"),
        pydantic.Field(alias="encodedCalibratedFringeSitePriorScore"),
    ] = None
    encoded_chard_xlq_hoax_prediction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedChardXlqHoaxPrediction"),
        pydantic.Field(
            alias="encodedChardXlqHoaxPrediction", description="An encoding of the Chard XLQ-hoax prediction in [0,1]."
        ),
    ] = None
    """
    An encoding of the Chard XLQ-hoax prediction in [0,1].
    """

    encoded_chard_xlq_translated_prediction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedChardXlqTranslatedPrediction"),
        pydantic.Field(
            alias="encodedChardXlqTranslatedPrediction",
            description="An encoding of the Chard XLQ prediction on translated content in [0,1].",
        ),
    ] = None
    """
    An encoding of the Chard XLQ prediction on translated content in [0,1].
    """

    encoded_chard_xlq_ymyl_prediction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedChardXlqYmylPrediction"),
        pydantic.Field(
            alias="encodedChardXlqYmylPrediction", description="An encoding of the Chard XLQ-YMYL prediction in [0,1]."
        ),
    ] = None
    """
    An encoding of the Chard XLQ-YMYL prediction in [0,1].
    """

    encoded_document_fringe_vulnerability: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedDocumentFringeVulnerability"),
        pydantic.Field(
            alias="encodedDocumentFringeVulnerability",
            description="An estimate of the vulnerability of this doc to show fringe content, based on the context around the document. Can be interpreted as a 'safe' QScore threshold to use (see go/doc-fringe-vulnerability for more info). Encoded for compactness and to restrict visibility. Please contact fringe-ranking@ to get access to quality_fringe::DocumentFringeVulnerabilityEncoding to decode this field.",
        ),
    ] = None
    """
    An estimate of the vulnerability of this doc to show fringe content, based on the context around the document. Can be interpreted as a 'safe' QScore threshold to use (see go/doc-fringe-vulnerability for more info). Encoded for compactness and to restrict visibility. Please contact fringe-ranking@ to get access to quality_fringe::DocumentFringeVulnerabilityEncoding to decode this field.
    """

    encoded_entity_prior_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedEntityPriorScore"),
        pydantic.Field(
            alias="encodedEntityPriorScore",
            description="Highest entity prior seen for document's Headline and SingleTopic entities (see go/topicality-score for definitions of entity topicalities). Represents probability that a query is fringe, given that the entity is in the result set with topicality >= Headline. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.",
        ),
    ] = None
    """
    Highest entity prior seen for document's Headline and SingleTopic entities (see go/topicality-score for definitions of entity topicalities). Represents probability that a query is fringe, given that the entity is in the result set with topicality >= Headline. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.
    """

    encoded_fringe_prior_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedFringePriorScore"),
        pydantic.Field(
            alias="encodedFringePriorScore",
            description="Probability that a query is fringe, given this document is in the result set. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.",
        ),
    ] = None
    """
    Probability that a query is fringe, given this document is in the result set. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.
    """

    encoded_fringe_site_prior_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedFringeSitePriorScore"),
        pydantic.Field(
            alias="encodedFringeSitePriorScore",
            description="Probability that a query is fringe, given this document's site is in the result set. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.",
        ),
    ] = None
    """
    Probability that a query is fringe, given this document's site is in the result set. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API.
    """

    encoded_fringe_site_prior_score_for_qfs_training: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedFringeSitePriorScoreForQfsTraining"),
        pydantic.Field(
            alias="encodedFringeSitePriorScoreForQfsTraining",
            description="Probability that a query is fringe, given this document's site is in the result set. Does not use signals with a dependency on the QueryFringeScore of a document. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API. Will NOT be present if the fringe_site_prior_score_for_qfs_training is not significantly different from the site_prior_score.",
        ),
    ] = None
    """
    Probability that a query is fringe, given this document's site is in the result set. Does not use signals with a dependency on the QueryFringeScore of a document. Scores scaled to integers between 0 and 1000 for compactness. Scores must be interpreted through FringeQueryPriorEncoding::Decode API. Will NOT be present if the fringe_site_prior_score_for_qfs_training is not significantly different from the site_prior_score.
    """

    encoded_predicted_xlq_score_and_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedPredictedXlqScoreAndConfidence"),
        pydantic.Field(
            alias="encodedPredictedXlqScoreAndConfidence",
            description="A combined encoding of the pXLQ score in [0,1] and the confidence with which that score should be interpreted in [0,1].",
        ),
    ] = None
    """
    A combined encoding of the pXLQ score in [0,1] and the confidence with which that score should be interpreted in [0,1].
    """

    encoded_proximity_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodedProximityScore"),
        pydantic.Field(
            alias="encodedProximityScore",
            description="A score in [0, 1] representing the similarity of this doc to known fringe-vulnerable 'seeds'. See go/fringe-proximity for more information. Encoded for compactness and to restrict visibility.",
        ),
    ] = None
    """
    A score in [0, 1] representing the similarity of this doc to known fringe-vulnerable 'seeds'. See go/fringe-proximity for more information. Encoded for compactness and to restrict visibility.
    """

    sensitive_entities_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="sensitiveEntitiesIndices"),
        pydantic.Field(
            alias="sensitiveEntitiesIndices",
            description="Indices on the repository_webref::WebrefEntities::entity field of entities that represent a person or a group of people (aka sensitive entities).",
        ),
    ] = None
    """
    Indices on the repository_webref::WebrefEntities::entity field of entities that represent a person or a group of people (aka sensitive entities).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
