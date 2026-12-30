

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_preview_chosen_snippet_info_snippet_type import QualityPreviewChosenSnippetInfoSnippetType
from .quality_preview_chosen_snippet_info_tidbit_info import QualityPreviewChosenSnippetInfoTidbitInfo


class QualityPreviewChosenSnippetInfo(UniversalBaseModel):
    """
    Information for chosen snippet. Next ID: 8
    """

    is_vulgar: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVulgar"),
        pydantic.Field(alias="isVulgar", description="Whether this snippet is a vulgar candidate."),
    ] = None
    """
    Whether this snippet is a vulgar candidate.
    """

    leading_text_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="leadingTextType"), pydantic.Field(alias="leadingTextType")
    ] = None
    snippet_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetHtml"),
        pydantic.Field(alias="snippetHtml", description="The rendered snippet html."),
    ] = None
    """
    The rendered snippet html.
    """

    snippet_type: typing_extensions.Annotated[
        typing.Optional[QualityPreviewChosenSnippetInfoSnippetType],
        FieldMetadata(alias="snippetType"),
        pydantic.Field(alias="snippetType"),
    ] = None
    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source of the chosen snippet, decided in PORC. String value of quality.porc.TextSnippetCandidate.TextSnippetSource defined at google3/quality/porc/proto/text_snippet.proto
    """

    tidbits: typing.Optional[typing.List[QualityPreviewChosenSnippetInfoTidbitInfo]] = None
    trailing_ellipsis: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trailingEllipsis"),
        pydantic.Field(alias="trailingEllipsis", description="Whether this snippet has trailing ellipsis."),
    ] = None
    """
    Whether this snippet has trailing ellipsis.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
