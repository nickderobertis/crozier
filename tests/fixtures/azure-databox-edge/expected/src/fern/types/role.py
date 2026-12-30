

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .role_kind import RoleKind


class Role(ArmBaseModel):
    """
    Compute role.
    """

    kind: RoleKind = pydantic.Field()
    """
    Role type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
