

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dataset_response_dto import DatasetResponseDto
from .raw_client import AsyncRawDatasetsClient, RawDatasetsClient


class DatasetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatasetsClient
        """
        return self._raw_client

    def get_all_datasets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DatasetResponseDto]:
        """
        Retrieve all datasets from the database.

        Args:
            dataset_service (DatasetService): The service responsible for retrieving datasets.

        Returns:
            list: A list of all datasets.

        Raises:
            HTTPException: An error with status code 404 if no datasets are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetResponseDto]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.get_all_datasets()
        """
        _response = self._raw_client.get_all_datasets(request_options=request_options)
        return _response.data

    def get_all_datasets_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Retrieve the names of all datasets from the database.

        Args:
            dataset_service (DatasetService): The service responsible for retrieving dataset names.

        Returns:
            list[str]: A list of dataset names.

        Raises:
            HTTPException: An error with status code 404 if no dataset names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.get_all_datasets_name()
        """
        _response = self._raw_client.get_all_datasets_name(request_options=request_options)
        return _response.data

    def delete_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Delete a dataset from the database by its ID.

        Args:
            dataset_id (str): The unique identifier of the dataset to delete.
            dataset_service (DatasetService): The service responsible for deleting the dataset.

        Returns:
            dict[str, str]: A message indicating the successful deletion of the dataset.

        Raises:
            HTTPException: An error with status code 404 if the dataset is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.delete_dataset(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.delete_dataset(dataset_id, request_options=request_options)
        return _response.data


class AsyncDatasetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatasetsClient
        """
        return self._raw_client

    async def get_all_datasets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DatasetResponseDto]:
        """
        Retrieve all datasets from the database.

        Args:
            dataset_service (DatasetService): The service responsible for retrieving datasets.

        Returns:
            list: A list of all datasets.

        Raises:
            HTTPException: An error with status code 404 if no datasets are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetResponseDto]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.get_all_datasets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_datasets(request_options=request_options)
        return _response.data

    async def get_all_datasets_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve the names of all datasets from the database.

        Args:
            dataset_service (DatasetService): The service responsible for retrieving dataset names.

        Returns:
            list[str]: A list of dataset names.

        Raises:
            HTTPException: An error with status code 404 if no dataset names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.get_all_datasets_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_datasets_name(request_options=request_options)
        return _response.data

    async def delete_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Delete a dataset from the database by its ID.

        Args:
            dataset_id (str): The unique identifier of the dataset to delete.
            dataset_service (DatasetService): The service responsible for deleting the dataset.

        Returns:
            dict[str, str]: A message indicating the successful deletion of the dataset.

        Raises:
            HTTPException: An error with status code 404 if the dataset is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.delete_dataset(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dataset(dataset_id, request_options=request_options)
        return _response.data
