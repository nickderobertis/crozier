

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogProjectCreatedData(UniversalBaseModel):
    """
    The payload used to create the project.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project name.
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
