

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityAuthorityTopicEmbeddingsVersionedItem(UniversalBaseModel):
    """
    Proto populated into shards and copied to superroot. Message storing a versioned TopicEmbeddings scores. This is copied from TopicEmbeddings in docjoins.
    """

    page_embedding: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pageEmbedding"), pydantic.Field(alias="pageEmbedding")
    ] = None
    site_embedding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteEmbedding"),
        pydantic.Field(alias="siteEmbedding", description="Compressed site/page embeddings."),
    ] = None
    """
    Compressed site/page embeddings.
    """

    site_focus_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteFocusScore"),
        pydantic.Field(alias="siteFocusScore", description="Number denoting how much a site is focused on one topic."),
    ] = None
    """
    Number denoting how much a site is focused on one topic.
    """

    site_radius: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteRadius"),
        pydantic.Field(
            alias="siteRadius", description="The measure of how far page_embeddings deviate from the site_embedding."
        ),
    ] = None
    """
    The measure of how far page_embeddings deviate from the site_embedding.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="versionId"), pydantic.Field(alias="versionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
