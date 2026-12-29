

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.partner_direction import PartnerDirection
from ..types.partner_response_dto import PartnerResponseDto
from .raw_client import AsyncRawPartnersClient, RawPartnersClient


OMIT = typing.cast(typing.Any, ...)


class PartnersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPartnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPartnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPartnersClient
        """
        return self._raw_client

    def get_partners(
        self, *, direction: PartnerDirection, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PartnerResponseDto]:
        """
        Retrieve a list of partners with whom assets are shared.

        Parameters
        ----------
        direction : PartnerDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PartnerResponseDto]


        Examples
        --------
        from fern import FernApi, PartnerDirection

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.partners.get_partners(
            direction=PartnerDirection.SHARED_BY,
        )
        """
        _response = self._raw_client.get_partners(direction=direction, request_options=request_options)
        return _response.data

    def create_partner(
        self, *, shared_with_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Create a new partner to share assets with.

        Parameters
        ----------
        shared_with_id : str
            User ID to share with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.partners.create_partner(
            shared_with_id="sharedWithId",
        )
        """
        _response = self._raw_client.create_partner(shared_with_id=shared_with_id, request_options=request_options)
        return _response.data

    def create_partner_deprecated(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Create a new partner to share assets with.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.partners.create_partner_deprecated(
            id="id",
        )
        """
        _response = self._raw_client.create_partner_deprecated(id, request_options=request_options)
        return _response.data

    def update_partner(
        self, id: str, *, in_timeline: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Specify whether a partner's assets should appear in the user's timeline.

        Parameters
        ----------
        id : str

        in_timeline : bool
            Show partner assets in timeline

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.partners.update_partner(
            id="id",
            in_timeline=True,
        )
        """
        _response = self._raw_client.update_partner(id, in_timeline=in_timeline, request_options=request_options)
        return _response.data

    def remove_partner(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stop sharing assets with a partner.

        Parameters
        ----------
        id : str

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
        client.partners.remove_partner(
            id="id",
        )
        """
        _response = self._raw_client.remove_partner(id, request_options=request_options)
        return _response.data


class AsyncPartnersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPartnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPartnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPartnersClient
        """
        return self._raw_client

    async def get_partners(
        self, *, direction: PartnerDirection, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PartnerResponseDto]:
        """
        Retrieve a list of partners with whom assets are shared.

        Parameters
        ----------
        direction : PartnerDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PartnerResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PartnerDirection

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partners.get_partners(
                direction=PartnerDirection.SHARED_BY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_partners(direction=direction, request_options=request_options)
        return _response.data

    async def create_partner(
        self, *, shared_with_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Create a new partner to share assets with.

        Parameters
        ----------
        shared_with_id : str
            User ID to share with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partners.create_partner(
                shared_with_id="sharedWithId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_partner(
            shared_with_id=shared_with_id, request_options=request_options
        )
        return _response.data

    async def create_partner_deprecated(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Create a new partner to share assets with.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partners.create_partner_deprecated(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_partner_deprecated(id, request_options=request_options)
        return _response.data

    async def update_partner(
        self, id: str, *, in_timeline: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnerResponseDto:
        """
        Specify whether a partner's assets should appear in the user's timeline.

        Parameters
        ----------
        id : str

        in_timeline : bool
            Show partner assets in timeline

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnerResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partners.update_partner(
                id="id",
                in_timeline=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_partner(id, in_timeline=in_timeline, request_options=request_options)
        return _response.data

    async def remove_partner(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Stop sharing assets with a partner.

        Parameters
        ----------
        id : str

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
            await client.partners.remove_partner(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_partner(id, request_options=request_options)
        return _response.data
