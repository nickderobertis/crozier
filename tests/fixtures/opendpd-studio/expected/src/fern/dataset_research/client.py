

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dataset_publication import DatasetPublication
from ..types.publication_capability import PublicationCapability
from ..types.synthetic_suite import SyntheticSuite
from .raw_client import AsyncRawDatasetResearchClient, RawDatasetResearchClient
from .types.dataset_publication_draft_license import DatasetPublicationDraftLicense


OMIT = typing.cast(typing.Any, ...)


class DatasetResearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatasetResearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatasetResearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatasetResearchClient
        """
        return self._raw_client

    def publications(
        self, *, dataset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DatasetPublication]:
        """
        Parameters
        ----------
        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetPublication]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.publications()
        """
        _response = self._raw_client.publications(dataset_id=dataset_id, request_options=request_options)
        return _response.data

    def capability(self, *, request_options: typing.Optional[RequestOptions] = None) -> PublicationCapability:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicationCapability
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.capability()
        """
        _response = self._raw_client.capability(request_options=request_options)
        return _response.data

    def prepare(
        self,
        *,
        attribution: str,
        dataset_id: str,
        description: str,
        license: DatasetPublicationDraftLicense,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        attribution : str

        dataset_id : str

        description : str

        license : DatasetPublicationDraftLicense

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        from fern.dataset_research import DatasetPublicationDraftLicense

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.prepare(
            attribution="attribution",
            dataset_id="dataset_id",
            description="description",
            license=DatasetPublicationDraftLicense.CC010,
        )
        """
        _response = self._raw_client.prepare(
            attribution=attribution,
            dataset_id=dataset_id,
            description=description,
            license=license,
            request_options=request_options,
        )
        return _response.data

    def publication(
        self, publication_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        publication_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.publication(
            publication_id="publication_id",
        )
        """
        _response = self._raw_client.publication(publication_id, request_options=request_options)
        return _response.data

    def download(self, publication_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        publication_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.download(
            publication_id="publication_id",
        )
        """
        _response = self._raw_client.download(publication_id, request_options=request_options)
        return _response.data

    def submit(
        self,
        publication_id: str,
        *,
        package_sha256: str,
        publish_publicly: bool,
        rights_confirmed: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        publication_id : str

        package_sha256 : str

        publish_publicly : bool

        rights_confirmed : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.submit(
            publication_id="publication_id",
            package_sha256="package_sha256",
            publish_publicly=True,
            rights_confirmed=True,
        )
        """
        _response = self._raw_client.submit(
            publication_id,
            package_sha256=package_sha256,
            publish_publicly=publish_publicly,
            rights_confirmed=rights_confirmed,
            request_options=request_options,
        )
        return _response.data

    def synthetic(
        self,
        *,
        prefix: typing.Optional[str] = OMIT,
        repeats: typing.Optional[int] = OMIT,
        samples_per_capture: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyntheticSuite:
        """
        Parameters
        ----------
        prefix : typing.Optional[str]

        repeats : typing.Optional[int]

        samples_per_capture : typing.Optional[int]

        seed : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyntheticSuite
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.dataset_research.synthetic()
        """
        _response = self._raw_client.synthetic(
            prefix=prefix,
            repeats=repeats,
            samples_per_capture=samples_per_capture,
            seed=seed,
            request_options=request_options,
        )
        return _response.data


class AsyncDatasetResearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatasetResearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatasetResearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatasetResearchClient
        """
        return self._raw_client

    async def publications(
        self, *, dataset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DatasetPublication]:
        """
        Parameters
        ----------
        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetPublication]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.publications()


        asyncio.run(main())
        """
        _response = await self._raw_client.publications(dataset_id=dataset_id, request_options=request_options)
        return _response.data

    async def capability(self, *, request_options: typing.Optional[RequestOptions] = None) -> PublicationCapability:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicationCapability
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.capability()


        asyncio.run(main())
        """
        _response = await self._raw_client.capability(request_options=request_options)
        return _response.data

    async def prepare(
        self,
        *,
        attribution: str,
        dataset_id: str,
        description: str,
        license: DatasetPublicationDraftLicense,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        attribution : str

        dataset_id : str

        description : str

        license : DatasetPublicationDraftLicense

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        import asyncio

        from fern.dataset_research import DatasetPublicationDraftLicense

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.prepare(
                attribution="attribution",
                dataset_id="dataset_id",
                description="description",
                license=DatasetPublicationDraftLicense.CC010,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.prepare(
            attribution=attribution,
            dataset_id=dataset_id,
            description=description,
            license=license,
            request_options=request_options,
        )
        return _response.data

    async def publication(
        self, publication_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        publication_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.publication(
                publication_id="publication_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publication(publication_id, request_options=request_options)
        return _response.data

    async def download(
        self, publication_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        publication_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.download(
                publication_id="publication_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download(publication_id, request_options=request_options)
        return _response.data

    async def submit(
        self,
        publication_id: str,
        *,
        package_sha256: str,
        publish_publicly: bool,
        rights_confirmed: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetPublication:
        """
        Parameters
        ----------
        publication_id : str

        package_sha256 : str

        publish_publicly : bool

        rights_confirmed : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetPublication
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.submit(
                publication_id="publication_id",
                package_sha256="package_sha256",
                publish_publicly=True,
                rights_confirmed=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit(
            publication_id,
            package_sha256=package_sha256,
            publish_publicly=publish_publicly,
            rights_confirmed=rights_confirmed,
            request_options=request_options,
        )
        return _response.data

    async def synthetic(
        self,
        *,
        prefix: typing.Optional[str] = OMIT,
        repeats: typing.Optional[int] = OMIT,
        samples_per_capture: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyntheticSuite:
        """
        Parameters
        ----------
        prefix : typing.Optional[str]

        repeats : typing.Optional[int]

        samples_per_capture : typing.Optional[int]

        seed : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyntheticSuite
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dataset_research.synthetic()


        asyncio.run(main())
        """
        _response = await self._raw_client.synthetic(
            prefix=prefix,
            repeats=repeats,
            samples_per_capture=samples_per_capture,
            seed=seed,
            request_options=request_options,
        )
        return _response.data
