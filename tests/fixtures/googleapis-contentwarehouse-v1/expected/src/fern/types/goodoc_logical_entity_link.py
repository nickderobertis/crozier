

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocLogicalEntityLink(UniversalBaseModel):
    """
    NOTE(gponcin) 2008/11 This is repeated for articles where we may have multiple links in one entity. From Vivek (Atlantis): "The block segmenter outputs a list of headlines on a page as a single logical entity that we attach to the logicalentity(1) for the goodoc."
    """

    anchor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Anchor"),
        pydantic.Field(
            alias="Anchor",
            description="The preferred way to link to an element is to create an AnchorLabel in the target element and name it here. Multiple elements may contain the same Anchor string.",
        ),
    ] = None
    """
    The preferred way to link to an element is to create an AnchorLabel in the target element and name it here. Multiple elements may contain the same Anchor string.
    """

    block_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="BlockId"), pydantic.Field(alias="BlockId")
    ] = None
    doc_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DocId"),
        pydantic.Field(
            alias="DocId",
            description="Links may also specifically locate the target element with the following indices. Note that during the course of layout analysis, goodoc elements may move around, so such hard links should be created only very late (or not at all -- Anchors would be more reliable target addresses).",
        ),
    ] = None
    """
    Links may also specifically locate the target element with the following indices. Note that during the course of layout analysis, goodoc elements may move around, so such hard links should be created only very late (or not at all -- Anchors would be more reliable target addresses).
    """

    page_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="PageId"), pydantic.Field(alias="PageId")
    ] = None
    paragraph_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ParagraphId"), pydantic.Field(alias="ParagraphId")
    ] = None
    route_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="RouteId"), pydantic.Field(alias="RouteId")
    ] = None
    symbol_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="SymbolId"), pydantic.Field(alias="SymbolId")
    ] = None
    url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Url"),
        pydantic.Field(alias="Url", description="If not defined, link points to the current doc"),
    ] = None
    """
    If not defined, link points to the current doc
    """

    word_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="WordId"), pydantic.Field(alias="WordId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
