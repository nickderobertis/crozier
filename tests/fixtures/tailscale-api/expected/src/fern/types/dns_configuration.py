

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dns_configuration_preferences import DnsConfigurationPreferences
from .dns_configuration_resolver import DnsConfigurationResolver


class DnsConfiguration(UniversalBaseModel):
    nameservers: typing.Optional[typing.List[DnsConfigurationResolver]] = pydantic.Field(default=None)
    """
    Global DNS resolvers to use. If `preferences.overrideLocalDNS` is true, these override the local OS configuration; otherwise they are used as fallback resolvers.
    """

    split_dns: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[typing.List[DnsConfigurationResolver]]]],
        FieldMetadata(alias="splitDNS"),
        pydantic.Field(
            alias="splitDNS",
            description="Map of DNS name suffixes (domains) to lists of resolvers for Split DNS and advanced routing overlays.",
        ),
    ] = None
    """
    Map of DNS name suffixes (domains) to lists of resolvers for Split DNS and advanced routing overlays.
    """

    search_paths: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="searchPaths"),
        pydantic.Field(alias="searchPaths", description="Search domain paths to apply."),
    ] = None
    """
    Search domain paths to apply.
    """

    preferences: typing.Optional[DnsConfigurationPreferences] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
