

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blocklist_identifier_identifier_type import BlocklistIdentifierIdentifierType
from .blocklist_identifier_object import BlocklistIdentifierObject


class BlocklistIdentifier(UniversalBaseModel):
    object: typing.Optional[BlocklistIdentifierObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    id: typing.Optional[str] = None
    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    An email address, email domain, phone number or web3 wallet.
    """

    identifier_type: typing.Optional[BlocklistIdentifierIdentifierType] = None
    instance_id: typing.Optional[str] = None
    created_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of creation
    """

    updated_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
