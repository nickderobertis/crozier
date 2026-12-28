

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .health_status import HealthStatus


class HealthDto(UniversalBaseModel):
    status: HealthStatus = pydantic.Field()
    """
    Current connector operational status
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detailed status description
    """

    parts: typing.Optional[typing.Dict[str, "HealthDto"]] = pydantic.Field(default=None)
    """
    Nested status of services
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(HealthDto)
