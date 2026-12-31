

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DnsConfigurationResolver(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    IPv4 or IPv6 address of the DNS resolver.
    """

    use_with_exit_node: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useWithExitNode"),
        pydantic.Field(
            alias="useWithExitNode",
            description="If true, this resolver should still be used when a device is configured to use a Tailscale exit node. Requires Tailscale v1.88.1 or later.",
        ),
    ] = None
    """
    If true, this resolver should still be used when a device is configured to use a Tailscale exit node. Requires Tailscale v1.88.1 or later.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
