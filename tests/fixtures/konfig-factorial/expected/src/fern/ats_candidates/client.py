

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ats_candidate import AtsCandidate
from .raw_client import AsyncRawAtsCandidatesClient, RawAtsCandidatesClient
from .types.post_v1ats_candidates_request_source import PostV1AtsCandidatesRequestSource


OMIT = typing.cast(typing.Any, ...)


class AtsCandidatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAtsCandidatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAtsCandidatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAtsCandidatesClient
        """
        return self._raw_client

    def get_all_candidates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AtsCandidate]:
        """
        Fetch candidates data from Factorial. When using administrator-level API Credentials, all candidates associated with a company will be returned. When using non-admin level API credentials, only candidates that applied to a job for which the user is a hiring manager will be returned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsCandidate]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_candidates.get_all_candidates()
        """
        _response = self._raw_client.get_all_candidates(request_options=request_options)
        return _response.data

    def create_a_candidate(
        self,
        *,
        first_name: str,
        last_name: str,
        email: str,
        source: typing.Optional[PostV1AtsCandidatesRequestSource] = OMIT,
        medium: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCandidate:
        """
        Create candidates related to a particular company in an ATS

        Parameters
        ----------
        first_name : str

        last_name : str

        email : str

        source : typing.Optional[PostV1AtsCandidatesRequestSource]

        medium : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_candidates.create_a_candidate(
            first_name="Bob",
            last_name="Stone",
            email="bob_stone@factorial.co",
        )
        """
        _response = self._raw_client.create_a_candidate(
            first_name=first_name,
            last_name=last_name,
            email=email,
            source=source,
            medium=medium,
            request_options=request_options,
        )
        return _response.data

    def update_candidate(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        talent_pool: typing.Optional[bool] = OMIT,
        consent_to_talent_pool: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCandidate:
        """
        Update ATS Candidates data

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        email : typing.Optional[str]

        talent_pool : typing.Optional[bool]

        consent_to_talent_pool : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_candidates.update_candidate(
            id="id",
        )
        """
        _response = self._raw_client.update_candidate(
            id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            talent_pool=talent_pool,
            consent_to_talent_pool=consent_to_talent_pool,
            request_options=request_options,
        )
        return _response.data

    def delete_a_candidate(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AtsCandidate:
        """
        Deletes an existing candidate

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_candidates.delete_a_candidate(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_candidate(id, request_options=request_options)
        return _response.data


class AsyncAtsCandidatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAtsCandidatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAtsCandidatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAtsCandidatesClient
        """
        return self._raw_client

    async def get_all_candidates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AtsCandidate]:
        """
        Fetch candidates data from Factorial. When using administrator-level API Credentials, all candidates associated with a company will be returned. When using non-admin level API credentials, only candidates that applied to a job for which the user is a hiring manager will be returned.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsCandidate]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_candidates.get_all_candidates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_candidates(request_options=request_options)
        return _response.data

    async def create_a_candidate(
        self,
        *,
        first_name: str,
        last_name: str,
        email: str,
        source: typing.Optional[PostV1AtsCandidatesRequestSource] = OMIT,
        medium: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCandidate:
        """
        Create candidates related to a particular company in an ATS

        Parameters
        ----------
        first_name : str

        last_name : str

        email : str

        source : typing.Optional[PostV1AtsCandidatesRequestSource]

        medium : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_candidates.create_a_candidate(
                first_name="Bob",
                last_name="Stone",
                email="bob_stone@factorial.co",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_candidate(
            first_name=first_name,
            last_name=last_name,
            email=email,
            source=source,
            medium=medium,
            request_options=request_options,
        )
        return _response.data

    async def update_candidate(
        self,
        id: str,
        *,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        talent_pool: typing.Optional[bool] = OMIT,
        consent_to_talent_pool: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AtsCandidate:
        """
        Update ATS Candidates data

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        email : typing.Optional[str]

        talent_pool : typing.Optional[bool]

        consent_to_talent_pool : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_candidates.update_candidate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_candidate(
            id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            talent_pool=talent_pool,
            consent_to_talent_pool=consent_to_talent_pool,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_candidate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsCandidate:
        """
        Deletes an existing candidate

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsCandidate
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_candidates.delete_a_candidate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_candidate(id, request_options=request_options)
        return _response.data
