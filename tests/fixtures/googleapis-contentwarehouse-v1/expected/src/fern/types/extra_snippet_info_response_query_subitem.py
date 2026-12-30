

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExtraSnippetInfoResponseQuerySubitem(UniversalBaseModel):
    """
    A query term, phrase, or synonym. An original query term or phrase is called an "item". Each item may have more than one "subitem" if there are synonyms. In rare cases a subitem may correspond to multiple items, such as the subitem "cia" in the query [central intelligence agency].
    """

    is_highlighted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHighlighted"),
        pydantic.Field(alias="isHighlighted", description="Additional information from the SnippetQuery."),
    ] = None
    """
    Additional information from the SnippetQuery.
    """

    is_optional: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isOptional"), pydantic.Field(alias="isOptional")
    ] = None
    is_original: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOriginal"),
        pydantic.Field(
            alias="isOriginal",
            description="true iff this subitem was an original query term or phrase. Can only be false if want_all_query_subitems == true in the request.",
        ),
    ] = None
    """
    true iff this subitem was an original query term or phrase. Can only be false if want_all_query_subitems == true in the request.
    """

    items: typing.Optional[int] = pydantic.Field(default=None)
    """
    a bitvector of the query items corresponding to this subitem. Typically only one bit is set, but see comment above.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    text associated with this query item
    """

    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    the weight of this query item, as calculated by SubitemWeight(): https://qwiki.corp.google.com/display/Q/SnippetWeights
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
