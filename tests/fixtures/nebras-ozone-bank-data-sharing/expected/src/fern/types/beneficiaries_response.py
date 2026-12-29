

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_beneficiary import CbuaeBeneficiary
from .meta import Meta


class BeneficiariesResponse(UniversalBaseModel):
    """
    Beneficiaries for a specific AccountId
    """

    data: typing.Optional[typing.List[CbuaeBeneficiary]] = pydantic.Field(default=None)
    """
    Primary data for the resource.
    """

    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
