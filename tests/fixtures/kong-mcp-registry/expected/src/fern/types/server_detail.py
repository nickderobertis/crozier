

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .icon import Icon
from .package import Package
from .remote_transport import RemoteTransport
from .repository import Repository
from .server_detail_meta import ServerDetailMeta


class ServerDetail(UniversalBaseModel):
    """
    Schema for a static representation of an MCP server. Used in various contexts related to discovery, installation, and configuration.
    """

    name: str = pydantic.Field()
    """
    Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.
    """

    description: str = pydantic.Field()
    """
    Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.
    """

    repository: typing.Optional[Repository] = pydantic.Field(default=None)
    """
    Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.
    """

    version: str = pydantic.Field()
    """
    Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').
    """

    website_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="websiteUrl"),
        pydantic.Field(
            alias="websiteUrl",
            description="Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.",
        ),
    ] = None
    """
    Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.
    """

    icons: typing.Optional[typing.List[Icon]] = pydantic.Field(default=None)
    """
    Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).
    """

    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="JSON Schema URI for this server.json format"),
    ] = None
    """
    JSON Schema URI for this server.json format
    """

    packages: typing.Optional[typing.List[Package]] = None
    remotes: typing.Optional[typing.List[RemoteTransport]] = None
    meta: typing_extensions.Annotated[
        typing.Optional[ServerDetailMeta],
        FieldMetadata(alias="_meta"),
        pydantic.Field(
            alias="_meta", description="Extension metadata using reverse DNS namespacing for vendor-specific data"
        ),
    ] = None
    """
    Extension metadata using reverse DNS namespacing for vendor-specific data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
