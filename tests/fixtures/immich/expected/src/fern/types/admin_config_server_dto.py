

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigServerDto(UniversalBaseModel):
    external_domain: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalDomain"),
        pydantic.Field(alias="externalDomain", description="External domain"),
    ]
    """
    External domain
    """

    login_page_message: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="loginPageMessage"),
        pydantic.Field(alias="loginPageMessage", description="Login page message"),
    ]
    """
    Login page message
    """

    public_users: typing_extensions.Annotated[
        bool, FieldMetadata(alias="publicUsers"), pydantic.Field(alias="publicUsers", description="Public users")
    ]
    """
    Public users
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
