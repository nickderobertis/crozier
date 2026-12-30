

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SipAuth(UniversalBaseModel):
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Digest auth username. Optional for whatsapp legs (defaults to `from` with '+' stripped, per Meta's spec).
    """

    password: str = pydantic.Field()
    """
    Digest auth password.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
