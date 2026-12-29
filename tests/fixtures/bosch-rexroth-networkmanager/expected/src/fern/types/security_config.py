

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .one_of_configurations import OneOfConfigurations


class SecurityConfig(UniversalBaseModel):
    """
    security configuration
    """

    enabled: bool = pydantic.Field()
    """
    if true, security configuration is enabled.
    """

    protocol: str = pydantic.Field()
    """
    security protocol
    """

    auth_method: typing_extensions.Annotated[
        str, FieldMetadata(alias="authMethod"), pydantic.Field(alias="authMethod", description="authentication method")
    ]
    """
    authentication method
    """

    configuration: OneOfConfigurations

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
