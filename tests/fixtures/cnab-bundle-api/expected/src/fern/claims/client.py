

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bundle import Bundle
from ..types.claim import Claim
from ..types.claim_list_response import ClaimListResponse
from .raw_client import AsyncRawClaimsClient, RawClaimsClient


OMIT = typing.cast(typing.Any, ...)


class ClaimsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClaimsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClaimsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClaimsClient
        """
        return self._raw_client

    def list_claims(
        self,
        *,
        installation: typing.Optional[str] = None,
        action: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClaimListResponse:
        """
        Parameters
        ----------
        installation : typing.Optional[str]
            Filter by installation name

        action : typing.Optional[str]
            Filter by action type

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimListResponse
            List of claims

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.claims.list_claims()
        """
        _response = self._raw_client.list_claims(
            installation=installation, action=action, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def create_claim(
        self,
        *,
        id: str,
        installation: str,
        action: str,
        bundle: Bundle,
        revision: str,
        created: dt.datetime,
        bundle_reference: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Claim:
        """
        Parameters
        ----------
        id : str
            The claim ID (ULID)

        installation : str
            The name of the installation

        action : str
            The name of the action (install, uninstall, upgrade, or custom)

        bundle : Bundle

        revision : str
            The revision ID (ULID)

        created : dt.datetime
            The date created (ISO-8601)

        bundle_reference : typing.Optional[str]
            A canonical reference to the bundle used

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Key/value pairs of parameter name to value

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Claim created successfully

        Examples
        --------
        import datetime

        from fern import Bundle, BundleSchemaVersion, FernApi, InvocationImage

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.claims.create_claim(
            id="01HQXYZ123456789ABCDEFGH",
            installation="my-wordpress-prod",
            action="install",
            bundle=Bundle(
                schema_version=BundleSchemaVersion.V1,
                name="my-wordpress-bundle",
                version="1.2.3",
                invocation_images=[
                    InvocationImage(
                        image="example.com/my-wordpress-bundle:1.2.3",
                        image_type="oci",
                    )
                ],
            ),
            bundle_reference="example.com/my-wordpress-bundle:1.2.3",
            revision="01HQXYZ123456789ABCDEFGI",
            created=datetime.datetime.fromisoformat(
                "2024-01-15 10:30:00+00:00",
            ),
            parameters={"site-name": "My Production Blog", "replica-count": 3},
        )
        """
        _response = self._raw_client.create_claim(
            id=id,
            installation=installation,
            action=action,
            bundle=bundle,
            revision=revision,
            created=created,
            bundle_reference=bundle_reference,
            parameters=parameters,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    def get_claim(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Claim:
        """
        Parameters
        ----------
        id : str
            Claim ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Claim details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.claims.get_claim(
            id="id",
        )
        """
        _response = self._raw_client.get_claim(id, request_options=request_options)
        return _response.data


class AsyncClaimsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClaimsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClaimsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClaimsClient
        """
        return self._raw_client

    async def list_claims(
        self,
        *,
        installation: typing.Optional[str] = None,
        action: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClaimListResponse:
        """
        Parameters
        ----------
        installation : typing.Optional[str]
            Filter by installation name

        action : typing.Optional[str]
            Filter by action type

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClaimListResponse
            List of claims

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.claims.list_claims()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_claims(
            installation=installation, action=action, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_claim(
        self,
        *,
        id: str,
        installation: str,
        action: str,
        bundle: Bundle,
        revision: str,
        created: dt.datetime,
        bundle_reference: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Claim:
        """
        Parameters
        ----------
        id : str
            The claim ID (ULID)

        installation : str
            The name of the installation

        action : str
            The name of the action (install, uninstall, upgrade, or custom)

        bundle : Bundle

        revision : str
            The revision ID (ULID)

        created : dt.datetime
            The date created (ISO-8601)

        bundle_reference : typing.Optional[str]
            A canonical reference to the bundle used

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Key/value pairs of parameter name to value

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Claim created successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Bundle, BundleSchemaVersion, InvocationImage

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.claims.create_claim(
                id="01HQXYZ123456789ABCDEFGH",
                installation="my-wordpress-prod",
                action="install",
                bundle=Bundle(
                    schema_version=BundleSchemaVersion.V1,
                    name="my-wordpress-bundle",
                    version="1.2.3",
                    invocation_images=[
                        InvocationImage(
                            image="example.com/my-wordpress-bundle:1.2.3",
                            image_type="oci",
                        )
                    ],
                ),
                bundle_reference="example.com/my-wordpress-bundle:1.2.3",
                revision="01HQXYZ123456789ABCDEFGI",
                created=datetime.datetime.fromisoformat(
                    "2024-01-15 10:30:00+00:00",
                ),
                parameters={"site-name": "My Production Blog", "replica-count": 3},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_claim(
            id=id,
            installation=installation,
            action=action,
            bundle=bundle,
            revision=revision,
            created=created,
            bundle_reference=bundle_reference,
            parameters=parameters,
            custom=custom,
            request_options=request_options,
        )
        return _response.data

    async def get_claim(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Claim:
        """
        Parameters
        ----------
        id : str
            Claim ID (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Claim
            Claim details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.claims.get_claim(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_claim(id, request_options=request_options)
        return _response.data
