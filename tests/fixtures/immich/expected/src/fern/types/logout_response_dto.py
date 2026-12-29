

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LogoutResponseDto(UniversalBaseModel):
    redirect_uri: typing_extensions.Annotated[
        str, FieldMetadata(alias="redirectUri"), pydantic.Field(alias="redirectUri", description="Redirect URI")
    ]
    """
    Redirect URI
    """

    successful: bool = pydantic.Field()
    """
    Logout successful
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
