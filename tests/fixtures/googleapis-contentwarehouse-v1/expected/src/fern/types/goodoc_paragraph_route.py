

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_route_point import GoodocRoutePoint


class GoodocParagraphRoute(UniversalBaseModel):
    end_point: typing_extensions.Annotated[
        typing.Optional[GoodocRoutePoint],
        FieldMetadata(alias="EndPoint"),
        pydantic.Field(alias="EndPoint", description="Route end point"),
    ] = None
    """
    Route end point
    """

    start_point: typing_extensions.Annotated[
        typing.Optional[GoodocRoutePoint],
        FieldMetadata(alias="StartPoint"),
        pydantic.Field(alias="StartPoint", description="Route start point"),
    ] = None
    """
    Route start point
    """

    weight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Weight"),
        pydantic.Field(alias="Weight", description="Route weight, i.e. route"),
    ] = None
    """
    Route weight, i.e. route
    """

    word: typing_extensions.Annotated[
        typing.Optional[typing.List["GoodocWord"]],
        FieldMetadata(alias="Word"),
        pydantic.Field(alias="Word", description="The array of words on this route"),
    ] = None
    """
    The array of words on this route
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_word import GoodocWord
from .goodoc_word_alternates import GoodocWordAlternates
from .goodoc_word_alternates_alternate import GoodocWordAlternatesAlternate

update_forward_refs(
    GoodocParagraphRoute,
    GoodocWord=GoodocWord,
    GoodocWordAlternates=GoodocWordAlternates,
    GoodocWordAlternatesAlternate=GoodocWordAlternatesAlternate,
)
