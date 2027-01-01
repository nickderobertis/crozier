

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.warning import Warning
from ..types.warning_count import WarningCount
from .raw_client import AsyncRawFinancialAssistanceWarningsClient, RawFinancialAssistanceWarningsClient
from .types.create_warning_request_type import CreateWarningRequestType
from .types.update_warning_request_status import UpdateWarningRequestStatus


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistanceWarningsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistanceWarningsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistanceWarningsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistanceWarningsClient
        """
        return self._raw_client

    def list_warnings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Warning]:
        """
        The acknowledgeable income warnings the caseworker reviews — unhandled incomes, significant changes, and income types still missing from SSBTEK. The daily prepare step reconciles them.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Warning]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_warnings.list_warnings(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list_warnings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def create_warning(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: CreateWarningRequestType,
        message: str,
        source_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Warning:
        """
        Creates an acknowledgeable income warning directly on the errand — the careM temp stage, with no Lifecare round-trip. The warning is created OPEN; use the PATCH endpoint to acknowledge or close it.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : CreateWarningRequestType
            The warning type

        message : str
            Human-readable warning text

        source_key : typing.Optional[str]
            A stable key for the income the warning concerns (benefit/incomeType) — the dedup key. Derived from the message when omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Warning
            Successful operation

        Examples
        --------
        from fern.financial_assistance_warnings import CreateWarningRequestType

        from fern import FernApi

        client = FernApi()
        client.financial_assistance_warnings.create_warning(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            type=CreateWarningRequestType.UNHANDLED_INCOME,
            message="Swish deposits: 2 400 kr - not transferred, requires manual assessment",
        )
        """
        _response = self._raw_client.create_warning(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            message=message,
            source_key=source_key,
            request_options=request_options,
        )
        return _response.data

    def update_warning(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        warning_id: str,
        *,
        status: UpdateWarningRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Warning:
        """
        A caseworker acknowledges (seen, kept on record), closes (dismisses), or re-opens a warning to OPEN (undoing an earlier acknowledge/close).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        warning_id : str

        status : UpdateWarningRequestStatus
            The target status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Warning
            Successful Operation

        Examples
        --------
        from fern.financial_assistance_warnings import UpdateWarningRequestStatus

        from fern import FernApi

        client = FernApi()
        client.financial_assistance_warnings.update_warning(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            warning_id="warningId",
            status=UpdateWarningRequestStatus.OPEN,
        )
        """
        _response = self._raw_client.update_warning(
            municipality_id, namespace, errand_id, warning_id, status=status, request_options=request_options
        )
        return _response.data

    def count_warnings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WarningCount:
        """
        How many warnings are still active (OPEN or ACKNOWLEDGED) — closed ones are not counted. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WarningCount
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_warnings.count_warnings(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.count_warnings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data


class AsyncFinancialAssistanceWarningsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistanceWarningsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistanceWarningsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistanceWarningsClient
        """
        return self._raw_client

    async def list_warnings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Warning]:
        """
        The acknowledgeable income warnings the caseworker reviews — unhandled incomes, significant changes, and income types still missing from SSBTEK. The daily prepare step reconciles them.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Warning]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_warnings.list_warnings(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_warnings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def create_warning(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: CreateWarningRequestType,
        message: str,
        source_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Warning:
        """
        Creates an acknowledgeable income warning directly on the errand — the careM temp stage, with no Lifecare round-trip. The warning is created OPEN; use the PATCH endpoint to acknowledge or close it.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : CreateWarningRequestType
            The warning type

        message : str
            Human-readable warning text

        source_key : typing.Optional[str]
            A stable key for the income the warning concerns (benefit/incomeType) — the dedup key. Derived from the message when omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Warning
            Successful operation

        Examples
        --------
        import asyncio

        from fern.financial_assistance_warnings import CreateWarningRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_warnings.create_warning(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                type=CreateWarningRequestType.UNHANDLED_INCOME,
                message="Swish deposits: 2 400 kr - not transferred, requires manual assessment",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_warning(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            message=message,
            source_key=source_key,
            request_options=request_options,
        )
        return _response.data

    async def update_warning(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        warning_id: str,
        *,
        status: UpdateWarningRequestStatus,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Warning:
        """
        A caseworker acknowledges (seen, kept on record), closes (dismisses), or re-opens a warning to OPEN (undoing an earlier acknowledge/close).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        warning_id : str

        status : UpdateWarningRequestStatus
            The target status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Warning
            Successful Operation

        Examples
        --------
        import asyncio

        from fern.financial_assistance_warnings import UpdateWarningRequestStatus

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_warnings.update_warning(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                warning_id="warningId",
                status=UpdateWarningRequestStatus.OPEN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_warning(
            municipality_id, namespace, errand_id, warning_id, status=status, request_options=request_options
        )
        return _response.data

    async def count_warnings(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WarningCount:
        """
        How many warnings are still active (OPEN or ACKNOWLEDGED) — closed ones are not counted. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WarningCount
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_warnings.count_warnings(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_warnings(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data
