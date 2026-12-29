

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_provider_status import AdminProviderStatus


class AdminStatus(UniversalBaseModel):
    """
    The whole settings page in one GET — one entry per provider.
    """

    providers: typing.List[AdminProviderStatus]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
