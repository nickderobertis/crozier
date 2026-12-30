

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assigned_to import AssignedTo
from .provider_id import ProviderId
from .relay_hint import RelayHint
from .requirement_id import RequirementId
from .requirement_status import RequirementStatus
from .requirement_type import RequirementType
from .timestamp import Timestamp


class RequirementInstance(UniversalBaseModel):
    requirement_id: RequirementId
    label: typing.Optional[str] = None
    type: RequirementType
    assigned_to: AssignedTo
    status: RequirementStatus
    depends_on: typing.Optional[typing.List[RequirementId]] = None
    fulfilled_by: typing.Optional[ProviderId] = None
    fulfilled_at: typing.Optional[Timestamp] = None
    attestation_token: typing.Optional[str] = None
    skip_reason: typing.Optional[str] = None
    rejection_reason: typing.Optional[str] = None
    relay: typing.Optional[RelayHint] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
