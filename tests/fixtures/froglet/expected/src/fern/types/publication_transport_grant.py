

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_transport_grant_transport import PublicationTransportGrantTransport


class PublicationTransportGrant(UniversalBaseModel):
    transport: PublicationTransportGrantTransport
    service_id: str
    revision_hash: str
    offer_id: str
    offer_hash: str
    activation_token: str
    public_url: str
    relay_control_url: str = pydantic.Field()
    """
    Exact control endpoint this durable authorization permits the node to dial.
    """

    created_at: int
    updated_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
