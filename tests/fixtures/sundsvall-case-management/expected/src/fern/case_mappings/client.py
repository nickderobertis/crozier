

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.case_mapping import CaseMapping
from .raw_client import AsyncRawCaseMappingsClient, RawCaseMappingsClient


class CaseMappingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCaseMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCaseMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCaseMappingsClient
        """
        return self._raw_client

    def get_case_mapping(
        self,
        municipality_id: str,
        *,
        external_case_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaseMapping]:
        """
        Returns the connection between externalCaseId and the case in the underlying system.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : typing.Optional[str]
            External case id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseMapping]
            OK - Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.case_mappings.get_case_mapping(
            municipality_id="municipalityId",
        )
        """
        _response = self._raw_client.get_case_mapping(
            municipality_id, external_case_id=external_case_id, request_options=request_options
        )
        return _response.data


class AsyncCaseMappingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCaseMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCaseMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCaseMappingsClient
        """
        return self._raw_client

    async def get_case_mapping(
        self,
        municipality_id: str,
        *,
        external_case_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaseMapping]:
        """
        Returns the connection between externalCaseId and the case in the underlying system.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : typing.Optional[str]
            External case id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaseMapping]
            OK - Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.case_mappings.get_case_mapping(
                municipality_id="municipalityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_case_mapping(
            municipality_id, external_case_id=external_case_id, request_options=request_options
        )
        return _response.data
