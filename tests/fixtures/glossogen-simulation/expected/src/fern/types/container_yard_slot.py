

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_container import ContainerYardContainer


class ContainerYardSlot(UniversalBaseModel):
    """
    One slot in the yard and the container in it (or empty).
    """

    slot: int
    container: typing.Optional[ContainerYardContainer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
