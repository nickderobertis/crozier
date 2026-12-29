

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawExportsClient, RawExportsClient


class ExportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExportsClient
        """
        return self._raw_client

    def export_dataset_json(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset images and metadata as streaming JSON.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as JSON

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.export_dataset_json(
            dataset_id=1,
        )
        """
        _response = self._raw_client.export_dataset_json(dataset_id, request_options=request_options)
        return _response.data

    def export_dataset_csv(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset images and metadata as streaming CSV.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as CSV

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.export_dataset_csv(
            dataset_id=1,
        )
        """
        _response = self._raw_client.export_dataset_csv(dataset_id, request_options=request_options)
        return _response.data

    def export_dataset_zip(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset as a ZIP archive with images and metadata.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as ZIP

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.export_dataset_zip(
            dataset_id=1,
        )
        """
        _response = self._raw_client.export_dataset_zip(dataset_id, request_options=request_options)
        return _response.data

    def download_dataset_image(
        self, dataset_id: int, image_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download a specific image file from a dataset.

        Parameters
        ----------
        dataset_id : int

        image_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Image downloaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.download_dataset_image(
            dataset_id=1,
            image_id=1,
        )
        """
        _response = self._raw_client.download_dataset_image(dataset_id, image_id, request_options=request_options)
        return _response.data


class AsyncExportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExportsClient
        """
        return self._raw_client

    async def export_dataset_json(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset images and metadata as streaming JSON.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as JSON

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.export_dataset_json(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_dataset_json(dataset_id, request_options=request_options)
        return _response.data

    async def export_dataset_csv(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset images and metadata as streaming CSV.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as CSV

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.export_dataset_csv(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_dataset_csv(dataset_id, request_options=request_options)
        return _response.data

    async def export_dataset_zip(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Export dataset as a ZIP archive with images and metadata.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Dataset exported successfully as ZIP

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.export_dataset_zip(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_dataset_zip(dataset_id, request_options=request_options)
        return _response.data

    async def download_dataset_image(
        self, dataset_id: int, image_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download a specific image file from a dataset.

        Parameters
        ----------
        dataset_id : int

        image_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Image downloaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.download_dataset_image(
                dataset_id=1,
                image_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_dataset_image(dataset_id, image_id, request_options=request_options)
        return _response.data
