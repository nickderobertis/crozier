

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogProjectUpdatedChangesRequested(UniversalBaseModel):
    """
    The payload used to update the project.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the project as seen on the dashboard.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
