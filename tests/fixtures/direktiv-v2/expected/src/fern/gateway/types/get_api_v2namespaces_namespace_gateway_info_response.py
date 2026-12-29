

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceGatewayInfoResponse(UniversalBaseModel):
    errors: typing.Optional[typing.List[str]] = None
    warnings: typing.Optional[typing.List[str]] = None
    file_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    path to file in file tree
    """

    spec: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    contains an OpenAPI spec object. The paths section is replaced based on the routes in the namespace. 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
