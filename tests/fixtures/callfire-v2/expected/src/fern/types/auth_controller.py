

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .auth_controller_auth_brand import AuthControllerAuthBrand


class AuthController(UniversalBaseModel):
    """
    ~
    """

    admin: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    auth_brand: typing_extensions.Annotated[
        typing.Optional[AuthControllerAuthBrand],
        FieldMetadata(alias="authBrand"),
        pydantic.Field(alias="authBrand", description="~"),
    ] = None
    """
    ~
    """

    auth_token: typing_extensions.Annotated[
        typing.Optional["AuthToken"], FieldMetadata(alias="authToken"), pydantic.Field(alias="authToken")
    ] = None
    migration: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .auth_token import AuthToken

update_forward_refs(AuthController, AuthToken=AuthToken)
