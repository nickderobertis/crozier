

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RdnMappedField(UniversalBaseModel):
    """
    Maps an attribute value to an X.509 RDN component
    """

    rdn: str = pydantic.Field()
    """
    RDN code (e.g. "CN") or dotted-decimal OID; resolved via the OID registry
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
