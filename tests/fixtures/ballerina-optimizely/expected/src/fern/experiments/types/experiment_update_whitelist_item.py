

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExperimentUpdateWhitelistItem(UniversalBaseModel):
    user_id: str = pydantic.Field()
    """
    The ID of the user being whitelisted
    """

    variation_id: int = pydantic.Field()
    """
    The unique identifier for the variation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
