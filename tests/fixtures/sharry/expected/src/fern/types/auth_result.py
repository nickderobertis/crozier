

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthResult(UniversalBaseModel):
    """
    The response to a authentication request.
    """

    id: str
    user: str
    admin: bool
    success: bool
    message: str
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The authentication token that should be used for
    subsequent requests to secured endpoints.
    """

    valid_ms: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="validMs"),
        pydantic.Field(alias="validMs", description="How long the token is valid in ms."),
    ]
    """
    How long the token is valid in ms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
