

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Status(UniversalBaseModel):
    """
    Overall status of a CNAB installation
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status identifier (Ready, Pending, Failed are well known)
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Details about the current status
    """

    components: typing.Optional[typing.Dict[str, "StatusComponent"]] = pydantic.Field(default=None)
    """
    Map of component names to their status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .status_component import StatusComponent

update_forward_refs(Status, StatusComponent=StatusComponent)
