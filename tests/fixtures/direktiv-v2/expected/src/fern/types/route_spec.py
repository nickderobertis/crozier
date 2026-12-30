

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_spec_x_direktiv_config import RouteSpecXDirektivConfig


class RouteSpec(UniversalBaseModel):
    """
    contains a pathItem object of the OpenAPI spec. There is a custom object describing the
    Direktiv specific configuration. Methods are added following the OpenAPI spec.
    """

    x_direktiv_config: typing_extensions.Annotated[
        typing.Optional[RouteSpecXDirektivConfig],
        FieldMetadata(alias="x-direktiv-config"),
        pydantic.Field(alias="x-direktiv-config"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
