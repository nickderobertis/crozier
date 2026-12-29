

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_vcs_branch_updated_properties import EventVcsBranchUpdatedProperties
from .event_vcs_branch_updated_type import EventVcsBranchUpdatedType


class EventVcsBranchUpdated(UniversalBaseModel):
    type: EventVcsBranchUpdatedType
    properties: EventVcsBranchUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
