

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DonateV1Privilege(UniversalBaseModel):
    """
    Privilege describes a perk granted by the item (e.g. colored nick, Discord role).
    """

    text: typing.Optional[str] = None
    icon: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
