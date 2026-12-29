

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityProtocol(UniversalBaseModel):
    """
    security protocol
    """

    id: str = pydantic.Field()
    """
    protocol id
    """

    name: str = pydantic.Field()
    """
    display name of protocol
    """

    auth_methods: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="authMethods"),
        pydantic.Field(alias="authMethods", description="supported authentication methods"),
    ]
    """
    supported authentication methods
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
