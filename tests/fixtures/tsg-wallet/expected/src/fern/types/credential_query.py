

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .claims_query import ClaimsQuery
from .credential_meta import CredentialMeta
from .credential_query_format import CredentialQueryFormat
from .trusted_authorities_query import TrustedAuthoritiesQuery


class CredentialQuery(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for this credential query
    """

    format: CredentialQueryFormat = pydantic.Field()
    """
    Credential format identifier
    """

    multiple: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether multiple credentials can be returned for this query
    """

    meta: CredentialMeta = pydantic.Field()
    """
    Format-specific metadata and constraints
    """

    trusted_authorities: typing.Optional[typing.List[TrustedAuthoritiesQuery]] = pydantic.Field(default=None)
    """
    Trusted authorities or trust frameworks
    """

    require_cryptographic_holder_binding: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether cryptographic holder binding is required
    """

    claims: typing.Optional[typing.List[ClaimsQuery]] = pydantic.Field(default=None)
    """
    Specific claims to request from the credential
    """

    claim_sets: typing.Optional[typing.List[typing.List[str]]] = pydantic.Field(default=None)
    """
    Alternative combinations of claims
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
