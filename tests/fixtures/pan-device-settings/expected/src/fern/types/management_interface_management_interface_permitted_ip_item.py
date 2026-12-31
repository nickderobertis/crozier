

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ManagementInterfaceManagementInterfacePermittedIpItem(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP address
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
