

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .credential_query import CredentialQuery
from .credential_set_query import CredentialSetQuery


class DcqlQuery(UniversalBaseModel):
    credentials: typing.List[CredentialQuery] = pydantic.Field()
    """
    Array of credential queries
    """

    credential_sets: typing.Optional[typing.List[CredentialSetQuery]] = pydantic.Field(default=None)
    """
    Optional credential set constraints
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
