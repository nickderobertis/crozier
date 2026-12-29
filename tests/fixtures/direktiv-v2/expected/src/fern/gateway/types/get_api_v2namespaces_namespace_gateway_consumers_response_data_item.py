

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceGatewayConsumersResponseDataItem(UniversalBaseModel):
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    unique username
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    password for basic authentication
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    api key for the user
    """

    tags: typing.Optional[typing.List[str]] = None
    groups: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
