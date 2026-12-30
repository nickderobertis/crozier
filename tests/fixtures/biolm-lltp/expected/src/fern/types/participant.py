

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_role import ParticipantRole
from .provider_id import ProviderId


class Participant(UniversalBaseModel):
    id: ProviderId
    role: ParticipantRole
    public_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Public key for signature verification
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
