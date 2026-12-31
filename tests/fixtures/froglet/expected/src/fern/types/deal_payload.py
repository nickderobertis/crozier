

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DealPayload(UniversalBaseModel):
    """
    Payload inside a `deal` SignedArtifact. Signed by the requester. Commits both parties to the terms established in the referenced quote.
    """

    requester_id: str
    provider_id: str
    quote_hash: str
    workload_hash: str
    confidential_session_hash: typing.Optional[str] = None
    extension_refs: typing.Optional[typing.List[str]] = None
    authority_ref: typing.Optional[str] = None
    supersedes_deal_hash: typing.Optional[str] = None
    client_nonce: typing.Optional[str] = None
    success_payment_hash: str = pydantic.Field()
    """
    SHA-256 hash of the success preimage. Used in Lightning hold-invoice settlement as the payment hash for the success leg.
    """

    admission_deadline: int = pydantic.Field()
    """
    Unix timestamp by which the provider must admit the deal.
    """

    completion_deadline: int = pydantic.Field()
    """
    Unix timestamp by which execution must complete.
    """

    acceptance_deadline: int = pydantic.Field()
    """
    Unix timestamp by which the requester must release the preimage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
