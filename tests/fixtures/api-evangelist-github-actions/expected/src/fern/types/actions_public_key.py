

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ActionsPublicKey(UniversalBaseModel):
    key_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier for the key.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Base64 encoded public key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
