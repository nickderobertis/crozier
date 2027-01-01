

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TravelRuleUpdateVaspDetails(UniversalBaseModel):
    did: str = pydantic.Field()
    """
    The decentralized identifier of the VASP
    """

    pii_didkey: str = pydantic.Field()
    """
    The PII DID key of the VASP
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
