

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProviderConfig(UniversalBaseModel):
    api_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKey"),
        pydantic.Field(alias="apiKey", description="API key for the provider"),
    ] = None
    """
    API key for the provider
    """

    base_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="baseURL"),
        pydantic.Field(alias="baseURL", description="Base URL for API requests"),
    ] = None
    """
    Base URL for API requests
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
