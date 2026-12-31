

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiAuthAdminTokenStatusResponse(UniversalBaseModel):
    configured: bool = pydantic.Field()
    """
    `AUDITOR_ADMIN_TOKEN` is set on the server.
    """

    unlocked: bool = pydantic.Field()
    """
    This request carried a valid cookie or header.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
