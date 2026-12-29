

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OAuthCallbackDto(UniversalBaseModel):
    code_verifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="codeVerifier"),
        pydantic.Field(alias="codeVerifier", description="OAuth code verifier (PKCE)"),
    ] = None
    """
    OAuth code verifier (PKCE)
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    OAuth state parameter
    """

    url: str = pydantic.Field()
    """
    OAuth callback URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
