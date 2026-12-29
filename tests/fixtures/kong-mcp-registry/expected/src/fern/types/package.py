

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .argument import Argument
from .key_value_input import KeyValueInput
from .local_transport import LocalTransport


class Package(UniversalBaseModel):
    registry_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="registryType"),
        pydantic.Field(
            alias="registryType",
            description="Registry type indicating how to download packages (e.g., 'npm', 'pypi', 'oci', 'nuget', 'mcpb')",
        ),
    ]
    """
    Registry type indicating how to download packages (e.g., 'npm', 'pypi', 'oci', 'nuget', 'mcpb')
    """

    registry_base_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="registryBaseUrl"),
        pydantic.Field(alias="registryBaseUrl", description="Base URL of the package registry"),
    ] = None
    """
    Base URL of the package registry
    """

    identifier: str = pydantic.Field()
    """
    Package identifier - either a package name (for registries) or URL (for direct downloads)
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Package version. Must be a specific version. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').
    """

    file_sha256: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileSha256"),
        pydantic.Field(
            alias="fileSha256",
            description="SHA-256 hash of the package file for integrity verification. Required for MCPB packages and optional for other package types. Authors are responsible for generating correct SHA-256 hashes when creating server.json. If present, MCP clients must validate the downloaded file matches the hash before running packages to ensure file integrity.",
        ),
    ] = None
    """
    SHA-256 hash of the package file for integrity verification. Required for MCPB packages and optional for other package types. Authors are responsible for generating correct SHA-256 hashes when creating server.json. If present, MCP clients must validate the downloaded file matches the hash before running packages to ensure file integrity.
    """

    runtime_hint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="runtimeHint"),
        pydantic.Field(
            alias="runtimeHint",
            description="A hint to help clients determine the appropriate runtime for the package. This field should be provided when `runtimeArguments` are present.",
        ),
    ] = None
    """
    A hint to help clients determine the appropriate runtime for the package. This field should be provided when `runtimeArguments` are present.
    """

    transport: LocalTransport = pydantic.Field()
    """
    Transport protocol configuration for the package
    """

    runtime_arguments: typing_extensions.Annotated[
        typing.Optional[typing.List[Argument]],
        FieldMetadata(alias="runtimeArguments"),
        pydantic.Field(
            alias="runtimeArguments",
            description="A list of arguments to be passed to the package's runtime command (such as docker or npx). The `runtimeHint` field should be provided when `runtimeArguments` are present.",
        ),
    ] = None
    """
    A list of arguments to be passed to the package's runtime command (such as docker or npx). The `runtimeHint` field should be provided when `runtimeArguments` are present.
    """

    package_arguments: typing_extensions.Annotated[
        typing.Optional[typing.List[Argument]],
        FieldMetadata(alias="packageArguments"),
        pydantic.Field(
            alias="packageArguments", description="A list of arguments to be passed to the package's binary."
        ),
    ] = None
    """
    A list of arguments to be passed to the package's binary.
    """

    environment_variables: typing_extensions.Annotated[
        typing.Optional[typing.List[KeyValueInput]],
        FieldMetadata(alias="environmentVariables"),
        pydantic.Field(
            alias="environmentVariables",
            description="A mapping of environment variables to be set when running the package.",
        ),
    ] = None
    """
    A mapping of environment variables to be set when running the package.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
