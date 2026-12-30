

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .passkey import Passkey
from .schemas_passkey_object import SchemasPasskeyObject


class SchemasPasskey(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: SchemasPasskeyObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    name: str
    last_used_at: int = pydantic.Field()
    """
    Unix timestamp of when the passkey was last used.
    """

    verification: typing.Optional[Passkey] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
