

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ComponentFirmwareHashStatusHashInProgress(UniversalBaseModel):
    """
    The hash is currently being calculated; the client should sleep briefly then check again.

    We expect this operation to take a handful of seconds in practice.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
