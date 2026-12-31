

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identifier_only_identity import IdentifierOnlyIdentity
from .sdk_bulk_create_update_trait_trait_value import SdkBulkCreateUpdateTraitTraitValue


class SdkBulkCreateUpdateTrait(UniversalBaseModel):
    identity: IdentifierOnlyIdentity
    trait_value: typing.Optional[SdkBulkCreateUpdateTraitTraitValue] = pydantic.Field(default=None)
    """
    Can be string, integer, float, or boolean
    """

    trait_key: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
