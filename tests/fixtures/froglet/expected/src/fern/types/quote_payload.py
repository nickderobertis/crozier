

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_limits import ExecutionLimits
from .quote_settlement_terms import QuoteSettlementTerms


class QuotePayload(UniversalBaseModel):
    """
    Payload inside a `quote` SignedArtifact. Issued by the provider in response to a quote request. Binds a requester, a workload, and settlement terms together with an expiry.
    """

    provider_id: str
    requester_id: str
    descriptor_hash: str
    offer_hash: str
    expires_at: int = pydantic.Field()
    """
    Unix timestamp after which this quote must not be used.
    """

    workload_kind: str
    workload_hash: str = pydantic.Field()
    """
    SHA-256 of the canonical workload specification.
    """

    confidential_session_hash: typing.Optional[str] = None
    capabilities_granted: typing.Optional[typing.List[str]] = None
    extension_refs: typing.Optional[typing.List[str]] = None
    quote_use: typing.Optional[str] = None
    settlement_terms: QuoteSettlementTerms
    execution_limits: ExecutionLimits

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
