

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bundle import Bundle


class Claim(UniversalBaseModel):
    """
    CNAB Claim representing an installation action
    """

    id: str = pydantic.Field()
    """
    The claim ID (ULID)
    """

    installation: str = pydantic.Field()
    """
    The name of the installation
    """

    action: str = pydantic.Field()
    """
    The name of the action (install, uninstall, upgrade, or custom)
    """

    bundle: Bundle
    bundle_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bundleReference"),
        pydantic.Field(alias="bundleReference", description="A canonical reference to the bundle used"),
    ] = None
    """
    A canonical reference to the bundle used
    """

    revision: str = pydantic.Field()
    """
    The revision ID (ULID)
    """

    created: dt.datetime = pydantic.Field()
    """
    The date created (ISO-8601)
    """

    parameters: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Key/value pairs of parameter name to value
    """

    custom: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Reserved for custom extensions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
