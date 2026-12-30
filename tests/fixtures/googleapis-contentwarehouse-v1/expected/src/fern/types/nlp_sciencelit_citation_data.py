

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_article_id import NlpSciencelitArticleId
from .nlp_sciencelit_author import NlpSciencelitAuthor
from .science_citation import ScienceCitation


class NlpSciencelitCitationData(UniversalBaseModel):
    """
    Next available ID: 8
    """

    article_id: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitArticleId]],
        FieldMetadata(alias="articleId"),
        pydantic.Field(alias="articleId"),
    ] = None
    author: typing.Optional[typing.List[NlpSciencelitAuthor]] = None
    external_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalLink"), pydantic.Field(alias="externalLink")
    ] = None
    full_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullText"), pydantic.Field(alias="fullText")
    ] = None
    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference used in text (e.g., PMC rid).
    """

    scholar_citation: typing_extensions.Annotated[
        typing.Optional[ScienceCitation],
        FieldMetadata(alias="scholarCitation"),
        pydantic.Field(alias="scholarCitation", description="Scholar citation information from scholar index."),
    ] = None
    """
    Scholar citation information from scholar index.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional information about the publication.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
