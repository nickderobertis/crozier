

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_lexical_range_category import RepositoryWebrefLexicalRangeCategory
from .repository_webref_lexical_range_direction import RepositoryWebrefLexicalRangeDirection


class RepositoryWebrefLexicalRange(UniversalBaseModel):
    """
    A single understood lexicon of the |category| on byte range from |begin_offset| (inclusive) to |end_offset| (exclusive). The offsets are all byte offsets relative to the full original query and cover both the mentions and surrounding markers.
    """

    begin_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginOffset"),
        pydantic.Field(alias="beginOffset", description="Begin byte offset relative to the full original query."),
    ] = None
    """
    Begin byte offset relative to the full original query.
    """

    category: typing.Optional[RepositoryWebrefLexicalRangeCategory] = None
    direction: typing.Optional[RepositoryWebrefLexicalRangeDirection] = pydantic.Field(default=None)
    """
    Direction defines the relation between the measurable aspect and the facet.
    """

    end_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endOffset"),
        pydantic.Field(alias="endOffset", description="End byte offset relative to the full original query."),
    ] = None
    """
    End byte offset relative to the full original query.
    """

    facet_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="facetMid"),
        pydantic.Field(alias="facetMid", description="The mid of the facet associated with ASPECT category."),
    ] = None
    """
    The mid of the facet associated with ASPECT category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
