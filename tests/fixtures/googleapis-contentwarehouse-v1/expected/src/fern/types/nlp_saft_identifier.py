

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_identifier_domain import NlpSaftIdentifierDomain


class NlpSaftIdentifier(UniversalBaseModel):
    """
    External identifier. An external identifier is a persistent identifier for an object within a domain.
    """

    domain: typing.Optional[NlpSaftIdentifierDomain] = pydantic.Field(default=None)
    """
    Domain for the identifier.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier within domain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
