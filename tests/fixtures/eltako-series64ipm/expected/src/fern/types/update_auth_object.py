

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateAuthObject(UniversalBaseModel):
    """
    Authentication object for firmware update
    """

    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    Certificate to authenticate a request on the update server.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
