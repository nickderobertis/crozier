

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permission_option_kind import PermissionOptionKind


class PermissionOptionSnapshot(UniversalBaseModel):
    """
    Permission option within a snapshot.
    """

    option_id: str
    name: str
    kind: PermissionOptionKind

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
