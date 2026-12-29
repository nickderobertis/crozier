

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_record import BaseRecord
from .srv_type import SrvType


class Srv(BaseRecord):
    """
    SRV records yo!
    """

    type: SrvType
    data: str = pydantic.Field()
    """
    The target hostname
    """

    priority: int = pydantic.Field()
    """
    SRV record priority, also known as preference. Lower values are usually preferred first
    """

    weight: int = pydantic.Field()
    """
    SRV record weight. Relevant if multiple records have same preference
    """

    port: int = pydantic.Field()
    """
    SRV record port. The port where the service is found.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
