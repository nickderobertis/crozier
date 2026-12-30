

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExtraSnippetInfoResponseMatchInfo(UniversalBaseModel):
    title_matches: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="titleMatches"),
        pydantic.Field(alias="titleMatches", description="bitvector of query items matching the title"),
    ] = None
    """
    bitvector of query items matching the title
    """

    url_matches: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="urlMatches"),
        pydantic.Field(alias="urlMatches", description="bitvector of query items matching the url"),
    ] = None
    """
    bitvector of query items matching the url
    """

    weighted_items: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="weightedItems"),
        pydantic.Field(alias="weightedItems", description="bitvector of query items considered by chooser"),
    ] = None
    """
    bitvector of query items considered by chooser
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
