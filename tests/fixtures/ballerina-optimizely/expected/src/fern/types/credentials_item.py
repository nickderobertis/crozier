

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CredentialsItem(UniversalBaseModel):
    """
    Credentials item containing information on access key and secrets
    """

    access_key_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accessKeyId"),
        pydantic.Field(alias="accessKeyId", description="AWS access key"),
    ] = None
    """
    AWS access key
    """

    expiration: typing.Optional[int] = pydantic.Field(default=None)
    """
    expiration time of the token in epoch time
    """

    secret_access_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secretAccessKey"),
        pydantic.Field(alias="secretAccessKey", description="AWS secret access key"),
    ] = None
    """
    AWS secret access key
    """

    session_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sessionToken"),
        pydantic.Field(alias="sessionToken", description="AWS session token"),
    ] = None
    """
    AWS session token
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
