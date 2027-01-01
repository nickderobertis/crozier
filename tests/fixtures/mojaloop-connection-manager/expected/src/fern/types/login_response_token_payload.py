

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LoginResponseTokenPayload(UniversalBaseModel):
    at_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    
    """

    aud: typing.Optional[str] = pydantic.Field(default=None)
    """
    
    """

    sub: typing.Optional[str] = pydantic.Field(default=None)
    """
    Subject
    """

    nbf: typing.Optional[int] = pydantic.Field(default=None)
    """
    
    """

    azp: typing.Optional[str] = pydantic.Field(default=None)
    """
    
    """

    amr: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    User groups
    """

    iss: typing.Optional[str] = pydantic.Field(default=None)
    """
    Issuer
    """

    groups: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    User groups
    """

    exp: typing.Optional[int] = pydantic.Field(default=None)
    """
    
    """

    iat: typing.Optional[int] = pydantic.Field(default=None)
    """
    
    """

    dfsp_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dfspId"),
        pydantic.Field(alias="dfspId", description="DFSP id. To be used when calling the API"),
    ] = None
    """
    DFSP id. To be used when calling the API
    """

    userguid: typing.Optional[str] = pydantic.Field(default=None)
    """
    GUID to be used for reset password
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
