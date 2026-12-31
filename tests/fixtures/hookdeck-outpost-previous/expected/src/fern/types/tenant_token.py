

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TenantToken(UniversalBaseModel):
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    JWT token scoped to the tenant for safe browser API calls.
    """

    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the tenant this token is scoped to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
