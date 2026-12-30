

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_name_ratings import RepositoryWebrefEntityNameRatings
from .repository_webref_mention_ratings import RepositoryWebrefMentionRatings
from .repository_webref_per_doc_relevance_rating import RepositoryWebrefPerDocRelevanceRating


class RepositoryWebrefPerDocRelevanceRatings(UniversalBaseModel):
    """
    Aggregates ratings by url/doc_fp.
    """

    doc_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docFp"),
        pydantic.Field(
            alias="docFp",
            description="- In topicality ratings this is Fingerprint2011() of the normalized cdoc. - In query-mention ratings this is a hash of the QueryJoin. - In doc-content-mention ratings this is a hash of a QueryJoin in which the mention rating task has been embedded. - ",
        ),
    ] = None
    """
    - In topicality ratings this is Fingerprint2011() of the normalized cdoc. - In query-mention ratings this is a hash of the QueryJoin. - In doc-content-mention ratings this is a hash of a QueryJoin in which the mention rating task has been embedded. - 
    """

    entity_name_rating: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefEntityNameRatings]],
        FieldMetadata(alias="entityNameRating"),
        pydantic.Field(alias="entityNameRating"),
    ] = None
    mention_rating: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionRatings]],
        FieldMetadata(alias="mentionRating"),
        pydantic.Field(alias="mentionRating"),
    ] = None
    task_level_rating: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefPerDocRelevanceRating]],
        FieldMetadata(alias="taskLevelRating"),
        pydantic.Field(alias="taskLevelRating"),
    ] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    - In topicality ratings this is the url of the document. - In query-mention ratings this is the query in format "en:US:query text". - In doc-content-mention ratings this is %x:%s where %x is the hex doc_fp of the cdoc (TODO(b/139799592) or sometimes the doc_fp below), and %s is the text of the eval range. - In entity-name ratings this is the MID of the entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
