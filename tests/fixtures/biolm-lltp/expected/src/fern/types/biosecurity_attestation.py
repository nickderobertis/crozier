

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .biosecurity_status import BiosecurityStatus
from .provider_id import ProviderId
from .timestamp import Timestamp


class BiosecurityAttestation(UniversalBaseModel):
    hop: int = pydantic.Field()
    """
    Position in provenance chain
    """

    screened_by: ProviderId
    status: BiosecurityStatus
    token: str
    screened_at: Timestamp

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
