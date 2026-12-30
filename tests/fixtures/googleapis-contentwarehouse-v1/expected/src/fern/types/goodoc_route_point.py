

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocRoutePoint(UniversalBaseModel):
    route_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="RouteIndex"),
        pydantic.Field(alias="RouteIndex", description="The sequential route number, starts at 0"),
    ] = None
    """
    The sequential route number, starts at 0
    """

    word_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="WordIndex"),
        pydantic.Field(alias="WordIndex", description="The sequential word number, starts at 0"),
    ] = None
    """
    The sequential word number, starts at 0
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
