

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_role_assignment_summary import FrozenRoleAssignmentSummary


class FrozenTeamAssignmentSummary(UniversalBaseModel):
    """
    Complete immutable schema-v1 execution authority for a modern run.
    """

    schema_version: typing.Optional[int] = None
    digest: str
    assignments: typing.List[FrozenRoleAssignmentSummary]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
