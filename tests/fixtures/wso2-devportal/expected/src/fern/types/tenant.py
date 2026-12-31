

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Tenant(UniversalBaseModel):
    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    tenant domain
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    current status of the tenant active/inactive
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
