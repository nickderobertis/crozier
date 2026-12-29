

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .o_auth_session_brand import OAuthSessionBrand
from .o_auth_session_grant_type import OAuthSessionGrantType


class OAuthSession(UniversalBaseModel):
    """
    ~
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId", description="~")
    ] = None
    """
    ~
    """

    actor: typing.Optional["OAuthSession"] = None
    brand: typing.Optional[OAuthSessionBrand] = pydantic.Field(default=None)
    """
    ~
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId", description="~")
    ] = None
    """
    ~
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    expires: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    grant_type: typing_extensions.Annotated[
        typing.Optional[OAuthSessionGrantType],
        FieldMetadata(alias="grantType"),
        pydantic.Field(alias="grantType", description="~"),
    ] = None
    """
    ~
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddress"), pydantic.Field(alias="ipAddress", description="~")
    ] = None
    """
    ~
    """

    issued: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    scope: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    sid: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="~")
    ] = None
    """
    ~
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    verification_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="verificationRequired"),
        pydantic.Field(alias="verificationRequired", description="~"),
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


update_forward_refs(OAuthSession)
