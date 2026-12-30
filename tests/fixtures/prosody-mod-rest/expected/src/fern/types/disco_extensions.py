

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .disco_extensions_identities_item import DiscoExtensionsIdentitiesItem


class DiscoExtensions(UniversalBaseModel):
    """
    A full response
    """

    features: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of URIs indicating supported features
    """

    identities: typing.Optional[typing.List[DiscoExtensionsIdentitiesItem]] = pydantic.Field(default=None)
    """
    List of abstract identities or types that describe the entity
    """

    node: typing.Optional[str] = None
    extensions: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
