

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .saml_connection import SamlConnection


class SamlConnections(UniversalBaseModel):
    data: typing.List[SamlConnection]
    total_count: int = pydantic.Field()
    """
    Total number of SAML Connections
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
