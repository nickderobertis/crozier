

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permission_option_snapshot import PermissionOptionSnapshot
from .tool_kind import ToolKind


class PermissionSnapshot(UniversalBaseModel):
    """
    Outstanding permission request in a state snapshot.
    """

    request_id: str
    description: str
    options: typing.List[PermissionOptionSnapshot]
    tool_call: typing.Optional[str] = None
    tool_kind: typing.Optional[ToolKind] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
