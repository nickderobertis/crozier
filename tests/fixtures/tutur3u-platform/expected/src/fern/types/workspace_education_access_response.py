

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceEducationAccessResponse(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the authenticated caller can access education features for the workspace. Legacy workspace, feature-flag, permission, and lookup failures return false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
