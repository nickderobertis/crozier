

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpComponentFirmwareSlot(UniversalBaseModel):
    """
    Identifier for an SP's component's firmware slot; e.g., slots 0 and 1 for the host boot flash.
    """

    slot: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
