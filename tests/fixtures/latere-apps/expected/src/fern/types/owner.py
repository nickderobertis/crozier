

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .owner_kind import OwnerKind


class Owner(UniversalBaseModel):
    """
    The account the app belongs to.
    """

    id: str = pydantic.Field()
    """
    The person's subject at the issuer, or the organization's id.
    """

    kind: OwnerKind

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
