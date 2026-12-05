

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VaultSelector(UniversalBaseModel):
    vault_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The vault's concrete id.
    """

    vault_alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    The vault's stable alias.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
