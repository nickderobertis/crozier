

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .allowlist_identifier_identifier_type import AllowlistIdentifierIdentifierType
from .allowlist_identifier_object import AllowlistIdentifierObject


class AllowlistIdentifier(UniversalBaseModel):
    object: typing.Optional[AllowlistIdentifierObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    id: typing.Optional[str] = None
    invitation_id: typing.Optional[str] = None
    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    An email address or a phone number.
    """

    identifier_type: typing.Optional[AllowlistIdentifierIdentifierType] = None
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
