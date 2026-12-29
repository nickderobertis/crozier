

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_container import ContainerYardContainer


class ContainerYardBatchItem(UniversalBaseModel):
    """
    One container in the round's batch: its attributes, intake slot, and target bay.
    """

    container: ContainerYardContainer
    intake_slot: int
    target_slot: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
