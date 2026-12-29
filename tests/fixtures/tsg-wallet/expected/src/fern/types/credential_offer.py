

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .credential_offer_grants import CredentialOfferGrants


class CredentialOffer(UniversalBaseModel):
    credential_issuer: str
    credential_configuration_ids: typing.List[str]
    grants: typing.Optional[CredentialOfferGrants] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
