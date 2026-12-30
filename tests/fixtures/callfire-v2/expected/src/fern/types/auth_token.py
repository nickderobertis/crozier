

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .auth_token_brand import AuthTokenBrand


class AuthToken(UniversalBaseModel):
    """
    ~
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId", description="~")
    ] = None
    """
    ~
    """

    admin_client: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="adminClient"), pydantic.Field(alias="adminClient", description="~")
    ] = None
    """
    ~
    """

    admin_token: typing_extensions.Annotated[
        typing.Optional["AuthToken"], FieldMetadata(alias="adminToken"), pydantic.Field(alias="adminToken")
    ] = None
    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    ~
    """

    brand: typing.Optional[AuthTokenBrand] = pydantic.Field(default=None)
    """
    ~
    """

    ez_spa_client: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ezSpaClient"), pydantic.Field(alias="ezSpaClient", description="~")
    ] = None
    """
    ~
    """

    migration: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    session: typing.Optional["OAuthSession"] = None
    session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sessionId"), pydantic.Field(alias="sessionId", description="~")
    ] = None
    """
    ~
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="~")
    ] = None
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


from .o_auth_session import OAuthSession

update_forward_refs(AuthToken, OAuthSession=OAuthSession)
