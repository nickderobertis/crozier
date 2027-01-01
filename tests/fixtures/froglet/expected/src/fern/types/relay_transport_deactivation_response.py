

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .relay_transport_deactivation_response_status import RelayTransportDeactivationResponseStatus


class RelayTransportDeactivationResponse(UniversalBaseModel):
    status: RelayTransportDeactivationResponseStatus
    public_url: str
    grant_removed: bool
    remaining_grants: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
