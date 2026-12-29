

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MustangReposWwwSnippetsOrganicListSnippetResponse(UniversalBaseModel):
    """
    Data to generate the list preview for organic list snippets.
    """

    header: typing.Optional[str] = pydantic.Field(default=None)
    """
    The texts of header and listing items.
    """

    header_title_redundancy: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="headerTitleRedundancy"),
        pydantic.Field(alias="headerTitleRedundancy", description="The ratio of header tokens covered by title."),
    ] = None
    """
    The ratio of header tokens covered by title.
    """

    header_used_in_snippet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="headerUsedInSnippet"),
        pydantic.Field(alias="headerUsedInSnippet", description="If the header being used in organic snippet."),
    ] = None
    """
    If the header being used in organic snippet.
    """

    items: typing.Optional[typing.List[str]] = None
    original_total_items: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originalTotalItems"),
        pydantic.Field(alias="originalTotalItems", description="The number of items in the original list."),
    ] = None
    """
    The number of items in the original list.
    """

    radish_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="radishScore"),
        pydantic.Field(alias="radishScore", description="The score of the radish signal."),
    ] = None
    """
    The score of the radish signal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
