

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .environment_approval_environments_item import EnvironmentApprovalEnvironmentsItem
from .environment_approval_state import EnvironmentApprovalState
from .simple_user import SimpleUser


class EnvironmentApproval(UniversalBaseModel):
    environments: typing.Optional[typing.List[EnvironmentApprovalEnvironmentsItem]] = None
    state: typing.Optional[EnvironmentApprovalState] = None
    user: typing.Optional[SimpleUser] = None
    comment: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
