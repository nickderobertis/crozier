

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .claim_description import ClaimDescription
from .extended_display import ExtendedDisplay


class CredentialMetadata(UniversalBaseModel):
    display: typing.Optional[typing.List[ExtendedDisplay]] = None
    claims: typing.Optional[typing.List[ClaimDescription]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
