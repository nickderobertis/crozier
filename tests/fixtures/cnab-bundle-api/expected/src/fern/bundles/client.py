

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action import Action
from ..types.bundle import Bundle
from ..types.bundle_list_response import BundleListResponse
from ..types.bundle_output import BundleOutput
from ..types.bundle_schema_version import BundleSchemaVersion
from ..types.claim import Claim
from ..types.credential import Credential
from ..types.definition import Definition
from ..types.image import Image
from ..types.invocation_image import InvocationImage
from ..types.maintainer import Maintainer
from ..types.parameter import Parameter
from .raw_client import AsyncRawBundlesClient, RawBundlesClient


OMIT = typing.cast(typing.Any, ...)


class BundlesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBundlesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBundlesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBundlesClient
        """
        return self._raw_client

    def list_bundles(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BundleListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        keyword : typing.Optional[str]
            Filter bundles by keyword

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BundleListResponse
            List of bundles

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.list_bundles()
        """
        _response = self._raw_client.list_bundles(
            limit=limit, offset=offset, keyword=keyword, request_options=request_options
        )
        return _response.data

    def create_bundle(
        self,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle created successfully

        Examples
        --------
        from fern import (
            Action,
            BundleOutput,
            BundleSchemaVersion,
            Credential,
            FernApi,
            Image,
            InvocationImage,
            Maintainer,
            Parameter,
            ParameterDestination,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.create_bundle(
            schema_version=BundleSchemaVersion.V1,
            name="my-wordpress-bundle",
            version="1.2.3",
            description="A complete WordPress installation with MySQL database",
            keywords=["wordpress", "blog", "cms", "mysql"],
            maintainers=[
                Maintainer(
                    name="Jane Developer",
                    email="jane@example.com",
                    url="https://example.com/maintainers/jane",
                )
            ],
            license="Apache-2.0",
            invocation_images=[
                InvocationImage(
                    image="example.com/my-wordpress-bundle:1.2.3",
                    image_type="oci",
                    content_digest="sha256:abc123def456...",
                    size=52428800,
                    media_type="application/vnd.oci.image.manifest.v1+json",
                    labels={
                        "org.opencontainers.image.title": "WordPress Bundle Installer"
                    },
                )
            ],
            images={
                "wordpress": Image(
                    image="wordpress:6.0",
                    image_type="oci",
                    description="WordPress application image",
                    content_digest="sha256:wordpress123...",
                ),
                "mysql": Image(
                    image="mysql:8.0",
                    image_type="oci",
                    description="MySQL database image",
                    content_digest="sha256:mysql456...",
                ),
            },
            credentials={
                "db-password": Credential(
                    description="Password for the MySQL database",
                    env="MYSQL_PASSWORD",
                    required=True,
                ),
                "admin-key": Credential(
                    description="Admin API key for WordPress",
                    path="/cnab/app/credentials/admin-key",
                    required=False,
                    apply_to=["install", "upgrade"],
                ),
            },
            parameters={
                "site-name": Parameter(
                    definition="site-name-def",
                    description="The name of your WordPress site",
                    destination=ParameterDestination(
                        env="WORDPRESS_SITE_NAME",
                    ),
                    required=True,
                ),
                "replica-count": Parameter(
                    definition="replica-count-def",
                    description="Number of WordPress replicas to deploy",
                    destination=ParameterDestination(
                        env="REPLICA_COUNT",
                    ),
                    apply_to=["install", "upgrade"],
                ),
            },
            definitions={
                "site-name-def": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 100,
                    "default": "My WordPress Site",
                },
                "replica-count-def": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 10,
                    "default": 2,
                },
                "db-connection-def": {
                    "type": "string",
                    "description": "Database connection string",
                },
            },
            outputs={
                "db-connection-string": BundleOutput(
                    definition="db-connection-def",
                    description="MySQL connection string for the application",
                    path="/cnab/app/outputs/db-connection",
                    apply_to=["install"],
                )
            },
            actions={
                "io.example.backup": Action(
                    description="Creates a backup of the WordPress database and files",
                    modifies=False,
                    stateless=False,
                ),
                "io.example.restore": Action(
                    description="Restores WordPress from a backup",
                    modifies=True,
                ),
            },
            custom={"io.example.metadata": {"category": "cms", "tier": "standard"}},
        )
        """
        _response = self._raw_client.create_bundle(
            schema_version=schema_version,
            name=name,
            version=version,
            invocation_images=invocation_images,
            description=description,
            keywords=keywords,
            maintainers=maintainers,
            license=license,
            images=images,
            credentials=credentials,
            parameters=parameters,
            definitions=definitions,
            outputs=outputs,
            actions=actions,
            required_extensions=required_extensions,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    def get_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.get_bundle(
            name="name",
        )
        """
        _response = self._raw_client.get_bundle(name, version=version, request_options=request_options)
        return _response.data

    def update_bundle(
        self,
        name_: str,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        name_ : str
            Bundle name

        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle updated successfully

        Examples
        --------
        from fern import (
            Action,
            BundleOutput,
            BundleSchemaVersion,
            Credential,
            FernApi,
            Image,
            InvocationImage,
            Maintainer,
            Parameter,
            ParameterDestination,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.update_bundle(
            name_="name",
            schema_version=BundleSchemaVersion.V1,
            name="my-wordpress-bundle",
            version="1.2.3",
            description="A complete WordPress installation with MySQL database",
            keywords=["wordpress", "blog", "cms", "mysql"],
            maintainers=[
                Maintainer(
                    name="Jane Developer",
                    email="jane@example.com",
                    url="https://example.com/maintainers/jane",
                )
            ],
            license="Apache-2.0",
            invocation_images=[
                InvocationImage(
                    image="example.com/my-wordpress-bundle:1.2.3",
                    image_type="oci",
                    content_digest="sha256:abc123def456...",
                    size=52428800,
                    media_type="application/vnd.oci.image.manifest.v1+json",
                    labels={
                        "org.opencontainers.image.title": "WordPress Bundle Installer"
                    },
                )
            ],
            images={
                "wordpress": Image(
                    image="wordpress:6.0",
                    image_type="oci",
                    description="WordPress application image",
                    content_digest="sha256:wordpress123...",
                ),
                "mysql": Image(
                    image="mysql:8.0",
                    image_type="oci",
                    description="MySQL database image",
                    content_digest="sha256:mysql456...",
                ),
            },
            credentials={
                "db-password": Credential(
                    description="Password for the MySQL database",
                    env="MYSQL_PASSWORD",
                    required=True,
                ),
                "admin-key": Credential(
                    description="Admin API key for WordPress",
                    path="/cnab/app/credentials/admin-key",
                    required=False,
                    apply_to=["install", "upgrade"],
                ),
            },
            parameters={
                "site-name": Parameter(
                    definition="site-name-def",
                    description="The name of your WordPress site",
                    destination=ParameterDestination(
                        env="WORDPRESS_SITE_NAME",
                    ),
                    required=True,
                ),
                "replica-count": Parameter(
                    definition="replica-count-def",
                    description="Number of WordPress replicas to deploy",
                    destination=ParameterDestination(
                        env="REPLICA_COUNT",
                    ),
                    apply_to=["install", "upgrade"],
                ),
            },
            definitions={
                "site-name-def": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 100,
                    "default": "My WordPress Site",
                },
                "replica-count-def": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 10,
                    "default": 2,
                },
                "db-connection-def": {
                    "type": "string",
                    "description": "Database connection string",
                },
            },
            outputs={
                "db-connection-string": BundleOutput(
                    definition="db-connection-def",
                    description="MySQL connection string for the application",
                    path="/cnab/app/outputs/db-connection",
                    apply_to=["install"],
                )
            },
            actions={
                "io.example.backup": Action(
                    description="Creates a backup of the WordPress database and files",
                    modifies=False,
                    stateless=False,
                ),
                "io.example.restore": Action(
                    description="Restores WordPress from a backup",
                    modifies=True,
                ),
            },
            custom={"io.example.metadata": {"category": "cms", "tier": "standard"}},
        )
        """
        _response = self._raw_client.update_bundle(
            name_,
            schema_version=schema_version,
            name=name,
            version=version,
            invocation_images=invocation_images,
            description=description,
            keywords=keywords,
            maintainers=maintainers,
            license=license,
            images=images,
            credentials=credentials,
            parameters=parameters,
            definitions=definitions,
            outputs=outputs,
            actions=actions,
            required_extensions=required_extensions,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    def delete_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.delete_bundle(
            name="name",
        )
        """
        _response = self._raw_client.delete_bundle(name, version=version, request_options=request_options)
        return _response.data

    def execute_bundle_action(
        self,
        name: str,
        action: str,
        *,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Claim:
        """
        Parameters
        ----------
        name : str
            Bundle name

        action : str
            Action to execute (install, upgrade, uninstall, or custom action)

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Parameter values for the action

        credentials : typing.Optional[typing.Dict[str, str]]
            Credential values for the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Action accepted for execution

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.bundles.execute_bundle_action(
            name="name",
            action="action",
            parameters={"site-name": "My New WordPress Site", "replica-count": 3},
            credentials={"db-password": "secure-password-here"},
        )
        """
        _response = self._raw_client.execute_bundle_action(
            name, action, parameters=parameters, credentials=credentials, request_options=request_options
        )
        return _response.data


class AsyncBundlesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBundlesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBundlesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBundlesClient
        """
        return self._raw_client

    async def list_bundles(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BundleListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        keyword : typing.Optional[str]
            Filter bundles by keyword

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BundleListResponse
            List of bundles

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.list_bundles()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bundles(
            limit=limit, offset=offset, keyword=keyword, request_options=request_options
        )
        return _response.data

    async def create_bundle(
        self,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle created successfully

        Examples
        --------
        import asyncio

        from fern import (
            Action,
            AsyncFernApi,
            BundleOutput,
            BundleSchemaVersion,
            Credential,
            Image,
            InvocationImage,
            Maintainer,
            Parameter,
            ParameterDestination,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.create_bundle(
                schema_version=BundleSchemaVersion.V1,
                name="my-wordpress-bundle",
                version="1.2.3",
                description="A complete WordPress installation with MySQL database",
                keywords=["wordpress", "blog", "cms", "mysql"],
                maintainers=[
                    Maintainer(
                        name="Jane Developer",
                        email="jane@example.com",
                        url="https://example.com/maintainers/jane",
                    )
                ],
                license="Apache-2.0",
                invocation_images=[
                    InvocationImage(
                        image="example.com/my-wordpress-bundle:1.2.3",
                        image_type="oci",
                        content_digest="sha256:abc123def456...",
                        size=52428800,
                        media_type="application/vnd.oci.image.manifest.v1+json",
                        labels={
                            "org.opencontainers.image.title": "WordPress Bundle Installer"
                        },
                    )
                ],
                images={
                    "wordpress": Image(
                        image="wordpress:6.0",
                        image_type="oci",
                        description="WordPress application image",
                        content_digest="sha256:wordpress123...",
                    ),
                    "mysql": Image(
                        image="mysql:8.0",
                        image_type="oci",
                        description="MySQL database image",
                        content_digest="sha256:mysql456...",
                    ),
                },
                credentials={
                    "db-password": Credential(
                        description="Password for the MySQL database",
                        env="MYSQL_PASSWORD",
                        required=True,
                    ),
                    "admin-key": Credential(
                        description="Admin API key for WordPress",
                        path="/cnab/app/credentials/admin-key",
                        required=False,
                        apply_to=["install", "upgrade"],
                    ),
                },
                parameters={
                    "site-name": Parameter(
                        definition="site-name-def",
                        description="The name of your WordPress site",
                        destination=ParameterDestination(
                            env="WORDPRESS_SITE_NAME",
                        ),
                        required=True,
                    ),
                    "replica-count": Parameter(
                        definition="replica-count-def",
                        description="Number of WordPress replicas to deploy",
                        destination=ParameterDestination(
                            env="REPLICA_COUNT",
                        ),
                        apply_to=["install", "upgrade"],
                    ),
                },
                definitions={
                    "site-name-def": {
                        "type": "string",
                        "minLength": 1,
                        "maxLength": 100,
                        "default": "My WordPress Site",
                    },
                    "replica-count-def": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 10,
                        "default": 2,
                    },
                    "db-connection-def": {
                        "type": "string",
                        "description": "Database connection string",
                    },
                },
                outputs={
                    "db-connection-string": BundleOutput(
                        definition="db-connection-def",
                        description="MySQL connection string for the application",
                        path="/cnab/app/outputs/db-connection",
                        apply_to=["install"],
                    )
                },
                actions={
                    "io.example.backup": Action(
                        description="Creates a backup of the WordPress database and files",
                        modifies=False,
                        stateless=False,
                    ),
                    "io.example.restore": Action(
                        description="Restores WordPress from a backup",
                        modifies=True,
                    ),
                },
                custom={"io.example.metadata": {"category": "cms", "tier": "standard"}},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bundle(
            schema_version=schema_version,
            name=name,
            version=version,
            invocation_images=invocation_images,
            description=description,
            keywords=keywords,
            maintainers=maintainers,
            license=license,
            images=images,
            credentials=credentials,
            parameters=parameters,
            definitions=definitions,
            outputs=outputs,
            actions=actions,
            required_extensions=required_extensions,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    async def get_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.get_bundle(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bundle(name, version=version, request_options=request_options)
        return _response.data

    async def update_bundle(
        self,
        name_: str,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bundle:
        """
        Parameters
        ----------
        name_ : str
            Bundle name

        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bundle
            Bundle updated successfully

        Examples
        --------
        import asyncio

        from fern import (
            Action,
            AsyncFernApi,
            BundleOutput,
            BundleSchemaVersion,
            Credential,
            Image,
            InvocationImage,
            Maintainer,
            Parameter,
            ParameterDestination,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.update_bundle(
                name_="name",
                schema_version=BundleSchemaVersion.V1,
                name="my-wordpress-bundle",
                version="1.2.3",
                description="A complete WordPress installation with MySQL database",
                keywords=["wordpress", "blog", "cms", "mysql"],
                maintainers=[
                    Maintainer(
                        name="Jane Developer",
                        email="jane@example.com",
                        url="https://example.com/maintainers/jane",
                    )
                ],
                license="Apache-2.0",
                invocation_images=[
                    InvocationImage(
                        image="example.com/my-wordpress-bundle:1.2.3",
                        image_type="oci",
                        content_digest="sha256:abc123def456...",
                        size=52428800,
                        media_type="application/vnd.oci.image.manifest.v1+json",
                        labels={
                            "org.opencontainers.image.title": "WordPress Bundle Installer"
                        },
                    )
                ],
                images={
                    "wordpress": Image(
                        image="wordpress:6.0",
                        image_type="oci",
                        description="WordPress application image",
                        content_digest="sha256:wordpress123...",
                    ),
                    "mysql": Image(
                        image="mysql:8.0",
                        image_type="oci",
                        description="MySQL database image",
                        content_digest="sha256:mysql456...",
                    ),
                },
                credentials={
                    "db-password": Credential(
                        description="Password for the MySQL database",
                        env="MYSQL_PASSWORD",
                        required=True,
                    ),
                    "admin-key": Credential(
                        description="Admin API key for WordPress",
                        path="/cnab/app/credentials/admin-key",
                        required=False,
                        apply_to=["install", "upgrade"],
                    ),
                },
                parameters={
                    "site-name": Parameter(
                        definition="site-name-def",
                        description="The name of your WordPress site",
                        destination=ParameterDestination(
                            env="WORDPRESS_SITE_NAME",
                        ),
                        required=True,
                    ),
                    "replica-count": Parameter(
                        definition="replica-count-def",
                        description="Number of WordPress replicas to deploy",
                        destination=ParameterDestination(
                            env="REPLICA_COUNT",
                        ),
                        apply_to=["install", "upgrade"],
                    ),
                },
                definitions={
                    "site-name-def": {
                        "type": "string",
                        "minLength": 1,
                        "maxLength": 100,
                        "default": "My WordPress Site",
                    },
                    "replica-count-def": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 10,
                        "default": 2,
                    },
                    "db-connection-def": {
                        "type": "string",
                        "description": "Database connection string",
                    },
                },
                outputs={
                    "db-connection-string": BundleOutput(
                        definition="db-connection-def",
                        description="MySQL connection string for the application",
                        path="/cnab/app/outputs/db-connection",
                        apply_to=["install"],
                    )
                },
                actions={
                    "io.example.backup": Action(
                        description="Creates a backup of the WordPress database and files",
                        modifies=False,
                        stateless=False,
                    ),
                    "io.example.restore": Action(
                        description="Restores WordPress from a backup",
                        modifies=True,
                    ),
                },
                custom={"io.example.metadata": {"category": "cms", "tier": "standard"}},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_bundle(
            name_,
            schema_version=schema_version,
            name=name,
            version=version,
            invocation_images=invocation_images,
            description=description,
            keywords=keywords,
            maintainers=maintainers,
            license=license,
            images=images,
            credentials=credentials,
            parameters=parameters,
            definitions=definitions,
            outputs=outputs,
            actions=actions,
            required_extensions=required_extensions,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    async def delete_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.delete_bundle(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bundle(name, version=version, request_options=request_options)
        return _response.data

    async def execute_bundle_action(
        self,
        name: str,
        action: str,
        *,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Claim:
        """
        Parameters
        ----------
        name : str
            Bundle name

        action : str
            Action to execute (install, upgrade, uninstall, or custom action)

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Parameter values for the action

        credentials : typing.Optional[typing.Dict[str, str]]
            Credential values for the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Action accepted for execution

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bundles.execute_bundle_action(
                name="name",
                action="action",
                parameters={"site-name": "My New WordPress Site", "replica-count": 3},
                credentials={"db-password": "secure-password-here"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_bundle_action(
            name, action, parameters=parameters, credentials=credentials, request_options=request_options
        )
        return _response.data
