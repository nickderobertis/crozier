

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1identities_response_trait_trait_value import V1IdentitiesResponseTraitTraitValue


class V1IdentitiesResponseTrait(UniversalBaseModel):
    """
    Represents a key-value pair associated with an identity.
    """

    trait_key: str
    trait_value: typing.Optional[V1IdentitiesResponseTraitTraitValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
