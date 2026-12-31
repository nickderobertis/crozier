

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_transport_grant import PublicationTransportGrant
from .relay_transport_activation_response_status import RelayTransportActivationResponseStatus


class RelayTransportActivationResponse(UniversalBaseModel):
    status: RelayTransportActivationResponseStatus
    public_url: str
    grant: PublicationTransportGrant
    remaining_grants: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
