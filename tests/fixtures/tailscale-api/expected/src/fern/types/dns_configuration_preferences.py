

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DnsConfigurationPreferences(UniversalBaseModel):
    override_local_dns: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="overrideLocalDNS"),
        pydantic.Field(
            alias="overrideLocalDNS",
            description="If true, resolvers in `nameservers` override the local OS DNS configuration; if false, local resolvers are used.",
        ),
    ] = None
    """
    If true, resolvers in `nameservers` override the local OS DNS configuration; if false, local resolvers are used.
    """

    magic_dns: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="magicDNS"),
        pydantic.Field(alias="magicDNS", description="Whether MagicDNS is enabled for this tailnet."),
    ] = None
    """
    Whether MagicDNS is enabled for this tailnet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
