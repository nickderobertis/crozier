

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_article_id import NlpSciencelitArticleId
from .nlp_sciencelit_article_metadata_metadata_source_item import NlpSciencelitArticleMetadataMetadataSourceItem
from .nlp_sciencelit_author import NlpSciencelitAuthor
from .nlp_sciencelit_dataset import NlpSciencelitDataset
from .nlp_sciencelit_mesh_heading import NlpSciencelitMeshHeading
from .nlp_sciencelit_publication_type import NlpSciencelitPublicationType
from .nlp_sciencelit_tokenized_text import NlpSciencelitTokenizedText
from .research_scam_v3restrict import ResearchScamV3Restrict


class NlpSciencelitArticleMetadata(UniversalBaseModel):
    """
    Next available ID: 20.
    """

    abstract: typing.Optional[NlpSciencelitTokenizedText] = pydantic.Field(default=None)
    """
    Abstract of article from metadata.
    """

    article_id: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitArticleId]],
        FieldMetadata(alias="articleId"),
        pydantic.Field(alias="articleId"),
    ] = None
    author: typing.Optional[typing.List[NlpSciencelitAuthor]] = pydantic.Field(default=None)
    """
    Author of article.
    """

    dataset: typing.Optional[typing.List[NlpSciencelitDataset]] = pydantic.Field(default=None)
    """
    Datasets referenced from this article.
    """

    date_str: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dateStr"),
        pydantic.Field(alias="dateStr", description="Most recent date YYYY-MM-DD."),
    ] = None
    """
    Most recent date YYYY-MM-DD.
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Citation for flagged for deletion by source.
    """

    heading: typing.Optional[typing.List[NlpSciencelitMeshHeading]] = pydantic.Field(default=None)
    """
    Mesh Terms.
    """

    issue: typing.Optional[str] = None
    journal: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of journal. For books: Journal = Publisher Volume = Collection
    """

    language: typing.Optional[str] = None
    last_revised_date_str: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastRevisedDateStr"),
        pydantic.Field(alias="lastRevisedDateStr", description="Last entry revision date YYYY-MM-DD."),
    ] = None
    """
    Last entry revision date YYYY-MM-DD.
    """

    metadata_source: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitArticleMetadataMetadataSourceItem]],
        FieldMetadata(alias="metadataSource"),
        pydantic.Field(alias="metadataSource"),
    ] = None
    parsed_from: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parsedFrom"),
        pydantic.Field(alias="parsedFrom", description="Source Pubmed/Medline XML file."),
    ] = None
    """
    Source Pubmed/Medline XML file.
    """

    pmid: typing.Optional[str] = pydantic.Field(default=None)
    """
    PMID of article (for non-pubmed data, this is the docid).
    """

    publication_type: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitPublicationType]],
        FieldMetadata(alias="publicationType"),
        pydantic.Field(alias="publicationType"),
    ] = None
    scam_restrict_tokens: typing_extensions.Annotated[
        typing.Optional[ResearchScamV3Restrict],
        FieldMetadata(alias="scamRestrictTokens"),
        pydantic.Field(
            alias="scamRestrictTokens",
            description="Optional ScaM restrict tokens to be added to all GFVs generated from this article's data.",
        ),
    ] = None
    """
    Optional ScaM restrict tokens to be added to all GFVs generated from this article's data.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of article.
    """

    url: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    URL(s) for the document. If possible, order by decreasing desirability.
    """

    volume: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSciencelitArticleMetadata)
