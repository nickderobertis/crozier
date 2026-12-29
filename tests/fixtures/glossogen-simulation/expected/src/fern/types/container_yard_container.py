

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_attribute import ContainerYardAttribute


class ContainerYardContainer(UniversalBaseModel):
    """
    A yard container described entirely by its ordered attribute bundle.
    """

    attributes: typing.List[ContainerYardAttribute]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
