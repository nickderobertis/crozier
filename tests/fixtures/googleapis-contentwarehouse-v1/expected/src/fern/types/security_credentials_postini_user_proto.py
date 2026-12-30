

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsPostiniUserProto(UniversalBaseModel):
    """
    See http://s/?fileprint=//depot/google3/security/authentication/postini/auth_token.proto
    """

    postini_user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postiniUserId"), pydantic.Field(alias="postiniUserId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
