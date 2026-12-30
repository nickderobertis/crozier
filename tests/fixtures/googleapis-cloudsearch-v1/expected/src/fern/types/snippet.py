

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .match_range import MatchRange


class Snippet(UniversalBaseModel):
    """
    Snippet of the search result, which summarizes the content of the resulting page.
    """

    match_ranges: typing_extensions.Annotated[
        typing.Optional[typing.List[MatchRange]],
        FieldMetadata(alias="matchRanges"),
        pydantic.Field(alias="matchRanges", description="The matched ranges in the snippet."),
    ] = None
    """
    The matched ranges in the snippet.
    """

    snippet: typing.Optional[str] = pydantic.Field(default=None)
    """
    The snippet of the document. May contain escaped HTML character that should be unescaped prior to rendering.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
