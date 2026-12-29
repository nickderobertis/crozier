

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vault_auth_response_auth_token_type import VaultAuthResponseAuthTokenType


class VaultAuthResponseAuth(UniversalBaseModel):
    client_token: str
    accessor: str
    token_policies: typing.List[str] = pydantic.Field()
    """
    A list of policies for the token. This must be a subset of the policies belonging to the token making the request, unless the calling token is root or contains sudo capabilities to auth/token/create. If not specified, defaults to all the policies of the calling token.
    """

    metadata: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Arbitrary key=value metadata to associate with the token
    """

    lease_duration: int
    renewable: bool
    entity_id: typing.Optional[str] = None
    token_type: VaultAuthResponseAuthTokenType
    orphan: bool
    mfa_requirement: typing.Optional[bool] = None
    num_uses: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
