

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class StatusComponent(UniversalBaseModel):
    """
    Status of a component in a CNAB installation
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status identifier
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Details about the current status
    """

    components: typing.Optional[typing.Dict[str, "StatusComponent"]] = pydantic.Field(default=None)
    """
    Nested components with their own status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(StatusComponent)
