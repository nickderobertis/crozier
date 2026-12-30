

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_reference_page_scores import RepositoryWebrefReferencePageScores


class RepositoryWebrefDetailedEntityScores(UniversalBaseModel):
    """
    Detailed scores about the topicality of an entity. Next available tag: 17
    """

    connectedness: typing.Optional[float] = pydantic.Field(default=None)
    """
    Represents how much the entity is connected/related to the other entities in the document. This signal partially influences the topicality score, but it is not totally aligned with it: an entity can be very related to the rest of the document, but not central for understanding it. Likewise, an entity can be central to understand a document, but not very related to the rest of the document. The value is in [0, 1].
    """

    doc_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="docScore"),
        pydantic.Field(
            alias="docScore",
            description="How well the document scores for the entity. The score is unnormalized, and serves as a relative ranking signal between different documents for an entity.",
        ),
    ] = None
    """
    How well the document scores for the entity. The score is unnormalized, and serves as a relative ranking signal between different documents for an entity.
    """

    is_author: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAuthor"),
        pydantic.Field(
            alias="isAuthor",
            description='True if the entity is the author of the document. This was mainly developed and tuned for news articles (e.g. /m/02x27qn on "www.vogue.com/article/flint-town-netflix") but is also popluated for other content (e.g. scientific articles). Important: the semantics of this field may change in the future or it might be removed and replaced with a different API. If you want to use this field, please reach out to ke-authors@ first.',
        ),
    ] = None
    """
    True if the entity is the author of the document. This was mainly developed and tuned for news articles (e.g. /m/02x27qn on "www.vogue.com/article/flint-town-netflix") but is also popluated for other content (e.g. scientific articles). Important: the semantics of this field may change in the future or it might be removed and replaced with a different API. If you want to use this field, please reach out to ke-authors@ first.
    """

    is_publisher: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPublisher"),
        pydantic.Field(
            alias="isPublisher",
            description='True if the entity is the publisher of the page (e.g. CNN on "http://www.cnn.com/foo/bar").',
        ),
    ] = None
    """
    True if the entity is the publisher of the page (e.g. CNN on "http://www.cnn.com/foo/bar").
    """

    is_reference_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReferencePage"),
        pydantic.Field(
            alias="isReferencePage",
            description="Set to true iff the entity matches the full URL of the document, meaning that it is a reference page or related page of the entity.",
        ),
    ] = None
    """
    Set to true iff the entity matches the full URL of the document, meaning that it is a reference page or related page of the entity.
    """

    normalized_topicality: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedTopicality"),
        pydantic.Field(
            alias="normalizedTopicality",
            description='Representation of the topicality score that is normalized in [0, 1] and which sum over all entities in the document is 1. It represents the "proportion" of the document that talks about the entity. This score is less human interpretable as the bucketized topicality score (EntityAnnotations.topicality_score), but is more suited for some usages like aggregations.',
        ),
    ] = None
    """
    Representation of the topicality score that is normalized in [0, 1] and which sum over all entities in the document is 1. It represents the "proportion" of the document that talks about the entity. This score is less human interpretable as the bucketized topicality score (EntityAnnotations.topicality_score), but is more suited for some usages like aggregations.
    """

    profile_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileUrl"),
        pydantic.Field(
            alias="profileUrl", description="Contains the link to the author's profile url on the platform."
        ),
    ] = None
    """
    Contains the link to the author's profile url on the platform.
    """

    reference_page_scores: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefReferencePageScores],
        FieldMetadata(alias="referencePageScores"),
        pydantic.Field(
            alias="referencePageScores",
            description="Signals used for mining new reference pages, set by the reference-page-scorer processor (that is turned off by default). This field is not populated, except for special reference page extraction runs.",
        ),
    ] = None
    """
    Signals used for mining new reference pages, set by the reference-page-scorer processor (that is turned off by default). This field is not populated, except for special reference page extraction runs.
    """

    relevance_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="relevanceScore"),
        pydantic.Field(
            alias="relevanceScore",
            description="Relevance score generated by a Machine Learning entity classifier. This signal is similar to topicality, but machine learning based and supported by EntitySignals, not Webref. See http://go/entityclassifier for details on the classifier.",
        ),
    ] = None
    """
    Relevance score generated by a Machine Learning entity classifier. This signal is similar to topicality, but machine learning based and supported by EntitySignals, not Webref. See http://go/entityclassifier for details on the classifier.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
