

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1identities_request_trait_input_trait_value import V1IdentitiesRequestTraitInputTraitValue


class V1IdentitiesRequestTraitInput(UniversalBaseModel):
    """
    Represents a key-value pair trait provided as input when creating or updating an identity.
    """

    trait_key: str
    trait_value: typing.Optional[V1IdentitiesRequestTraitInputTraitValue] = None
    transient: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
