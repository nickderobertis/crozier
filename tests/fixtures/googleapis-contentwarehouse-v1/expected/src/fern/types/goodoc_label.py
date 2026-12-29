

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_anchor_label import GoodocAnchorLabel
from .goodoc_break_label import GoodocBreakLabel
from .goodoc_char_label import GoodocCharLabel
from .goodoc_language_label import GoodocLanguageLabel
from .goodoc_semantic_label import GoodocSemanticLabel


class GoodocLabel(UniversalBaseModel):
    """
    Label aggregates all kinds of optional characteristics of page elements.
    """

    anchor_label: typing_extensions.Annotated[
        typing.Optional[typing.List[GoodocAnchorLabel]],
        FieldMetadata(alias="AnchorLabel"),
        pydantic.Field(alias="AnchorLabel", description="AnchorLabel identifies a link target."),
    ] = None
    """
    AnchorLabel identifies a link target.
    """

    break_label: typing_extensions.Annotated[
        typing.Optional[GoodocBreakLabel], FieldMetadata(alias="BreakLabel"), pydantic.Field(alias="BreakLabel")
    ] = None
    char_label: typing_extensions.Annotated[
        typing.Optional[GoodocCharLabel],
        FieldMetadata(alias="CharLabel"),
        pydantic.Field(alias="CharLabel", description="CharLabel is specifically intended for symbols"),
    ] = None
    """
    CharLabel is specifically intended for symbols
    """

    language_label: typing_extensions.Annotated[
        typing.Optional[typing.List[GoodocLanguageLabel]],
        FieldMetadata(alias="LanguageLabel"),
        pydantic.Field(
            alias="LanguageLabel",
            description="Languages used in the element (page, block, paragraph or word). Ordered by dominant-language first. Note: content scanjobs processed by the garbage_text_detector before CL 9223538 (Dec. 2008) have LanguageLabels in arbitrary order (within Page and Block elements) -- the confidence value should be inspected to find the dominant language guess for these, rather than just taking the first.",
        ),
    ] = None
    """
    Languages used in the element (page, block, paragraph or word). Ordered by dominant-language first. Note: content scanjobs processed by the garbage_text_detector before CL 9223538 (Dec. 2008) have LanguageLabels in arbitrary order (within Page and Block elements) -- the confidence value should be inspected to find the dominant language guess for these, rather than just taking the first.
    """

    semantic_label: typing_extensions.Annotated[
        typing.Optional[GoodocSemanticLabel],
        FieldMetadata(alias="SemanticLabel"),
        pydantic.Field(
            alias="SemanticLabel",
            description="SemanticLabel is defined in goodoc-semantics.proto, it allows rich annotation of content, identifying the nature of page elements.",
        ),
    ] = None
    """
    SemanticLabel is defined in goodoc-semantics.proto, it allows rich annotation of content, identifying the nature of page elements.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
