

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .route_spec import RouteSpec


class Route(UniversalBaseModel):
    file_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    path to file in file tree
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    full pattern including path_extension
    """

    spec: typing.Optional[RouteSpec] = pydantic.Field(default=None)
    """
    contains a pathItem object of the OpenAPI spec. There is a custom object describing the 
    Direktiv specific configuration. Methods are added following the OpenAPI spec.
    """

    errors: typing.Optional[typing.List[str]] = None
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
