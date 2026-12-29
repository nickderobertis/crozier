

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AeDebtorIndicatorsSupplementaryData(UniversalBaseModel):
    """
    Additional information that cannot be captured in the structured fields and/or any other specific block
    This may include information that is not available in the structured fields, such as a user's behavioural data
    like their typing speed and typing patterns.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
