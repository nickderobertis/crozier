

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRecruitmentClient, RawRecruitmentClient


class RecruitmentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRecruitmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRecruitmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRecruitmentClient
        """
        return self._raw_client

    def get_all_active_jobs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recruitment.get_all_active_jobs()
        """
        _response = self._raw_client.get_all_active_jobs(request_options=request_options)
        return _response.data

    def get_job_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recruitment.get_job_details(
            id=1,
        )
        """
        _response = self._raw_client.get_job_details(id, request_options=request_options)
        return _response.data

    def get_candidate(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recruitment.get_candidate(
            id=1,
        )
        """
        _response = self._raw_client.get_candidate(id, request_options=request_options)
        return _response.data

    def get_candidate_notes(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recruitment.get_candidate_notes(
            id=1,
        )
        """
        _response = self._raw_client.get_candidate_notes(id, request_options=request_options)
        return _response.data

    def get_candidate_interviews(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.recruitment.get_candidate_interviews(
            id=1,
        )
        """
        _response = self._raw_client.get_candidate_interviews(id, request_options=request_options)
        return _response.data


class AsyncRecruitmentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRecruitmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRecruitmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRecruitmentClient
        """
        return self._raw_client

    async def get_all_active_jobs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recruitment.get_all_active_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_active_jobs(request_options=request_options)
        return _response.data

    async def get_job_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recruitment.get_job_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_details(id, request_options=request_options)
        return _response.data

    async def get_candidate(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recruitment.get_candidate(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_candidate(id, request_options=request_options)
        return _response.data

    async def get_candidate_notes(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recruitment.get_candidate_notes(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_candidate_notes(id, request_options=request_options)
        return _response.data

    async def get_candidate_interviews(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recruitment.get_candidate_interviews(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_candidate_interviews(id, request_options=request_options)
        return _response.data
