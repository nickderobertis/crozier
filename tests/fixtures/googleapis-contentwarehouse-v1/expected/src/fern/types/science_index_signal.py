

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_index_signal_author import ScienceIndexSignalAuthor


class ScienceIndexSignal(UniversalBaseModel):
    html_title_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="HtmlTitleFp"),
        pydantic.Field(
            alias="HtmlTitleFp",
            description="Fingerprint of the html title of the page. This is useful for checking if we have the same version of the page as websearch.",
        ),
    ] = None
    """
    Fingerprint of the html title of the page. This is useful for checking if we have the same version of the page as websearch.
    """

    index_selection_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="IndexSelectionScore"),
        pydantic.Field(
            alias="IndexSelectionScore",
            description="Index selection score for websearch, bigger is better: (0.5,1.0] - prefer selection into the base index, (0.0,0.5] - prefer selection into the supplemental index.",
        ),
    ] = None
    """
    Index selection score for websearch, bigger is better: (0.5,1.0] - prefer selection into the base index, (0.0,0.5] - prefer selection into the supplemental index.
    """

    num_backward_links: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumBackwardLinks"),
        pydantic.Field(alias="NumBackwardLinks", description="Summary statistics."),
    ] = None
    """
    Summary statistics.
    """

    num_related: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NumRelated"), pydantic.Field(alias="NumRelated")
    ] = None
    num_versions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NumVersions"), pydantic.Field(alias="NumVersions")
    ] = None
    publication_day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="PublicationDay"), pydantic.Field(alias="PublicationDay")
    ] = None
    publication_month: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="PublicationMonth"), pydantic.Field(alias="PublicationMonth")
    ] = None
    publication_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PublicationYear"),
        pydantic.Field(alias="PublicationYear", description="Publication date."),
    ] = None
    """
    Publication date.
    """

    remove_link: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="RemoveLink"),
        pydantic.Field(
            alias="RemoveLink",
            description="Remove this URL from the index - error page, broken landing page, etc. DEPRECATED, was never used or even filled correctly.",
        ),
    ] = None
    """
    Remove this URL from the index - error page, broken landing page, etc. DEPRECATED, was never used or even filled correctly.
    """

    scholar_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ScholarId"),
        pydantic.Field(alias="ScholarId", description="For links from websearch to scholar."),
    ] = None
    """
    For links from websearch to scholar.
    """

    title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Title"),
        pydantic.Field(
            alias="Title",
            description="Title of the article. Its only filled in when the html title of the page isn't good.",
        ),
    ] = None
    """
    Title of the article. Its only filled in when the html title of the page isn't good.
    """

    visible_prefix_terms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="VisiblePrefixTerms"),
        pydantic.Field(
            alias="VisiblePrefixTerms",
            description="Length of document prefix that most users are likely to see. Only filled in when we index subscription fulltext but most users see abstracts. This is a conservative guesstimate - e.g., ACM shows fulltext to university/company subscribers (including Google employees) based on user's IP address, but we don't know subscriber IPs, so ACM's PDF pages would have ~500 in this field (estimated length of abstract).",
        ),
    ] = None
    """
    Length of document prefix that most users are likely to see. Only filled in when we index subscription fulltext but most users see abstracts. This is a conservative guesstimate - e.g., ACM shows fulltext to university/company subscribers (including Google employees) based on user's IP address, but we don't know subscriber IPs, so ACM's PDF pages would have ~500 in this field (estimated length of abstract).
    """

    author: typing.Optional[typing.List[ScienceIndexSignalAuthor]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
