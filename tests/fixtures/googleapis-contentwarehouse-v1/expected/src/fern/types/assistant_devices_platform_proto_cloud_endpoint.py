

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantDevicesPlatformProtoCloudEndpoint(UniversalBaseModel):
    """
    A cloud endpoints associates with this device, it can be used for query parsing, or cloud execution.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name for this cloud endpoint. It's unique per Locale. This is not an API resource name. Ex: sample-nlu-endpoint
    """

    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of scopes to be provided in the OAuth2 token. They must be a subset of the scopes registered in the Account Linking flow, or the request will fail. If the client itself provides the token, then this field is ignored.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL for this endpoint, it must start with https.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
