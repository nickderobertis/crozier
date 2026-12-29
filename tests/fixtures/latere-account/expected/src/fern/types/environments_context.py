

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .environments_context_tenant import EnvironmentsContextTenant


class EnvironmentsContext(UniversalBaseModel):
    default_environment: str = pydantic.Field()
    """
    The environment a manifest that names none runs in, an empty string where the deployment names none.
    """

    tenant: EnvironmentsContextTenant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
