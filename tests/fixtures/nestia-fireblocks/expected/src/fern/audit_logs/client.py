

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuditLogsClient, RawAuditLogsClient
from .types.get_audits_request_time_period import GetAuditsRequestTimePeriod


class AuditLogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuditLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuditLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuditLogsClient
        """
        return self._raw_client

    def get_audit_logs(
        self, *, time_period: GetAuditsRequestTimePeriod, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        time_period : GetAuditsRequestTimePeriod
            The last time period to fetch audit logs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.audit_logs import GetAuditsRequestTimePeriod

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.audit_logs.get_audit_logs(
            time_period=GetAuditsRequestTimePeriod.DAY,
        )
        """
        _response = self._raw_client.get_audit_logs(time_period=time_period, request_options=request_options)
        return _response.data


class AsyncAuditLogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuditLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuditLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuditLogsClient
        """
        return self._raw_client

    async def get_audit_logs(
        self, *, time_period: GetAuditsRequestTimePeriod, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        time_period : GetAuditsRequestTimePeriod
            The last time period to fetch audit logs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.audit_logs import GetAuditsRequestTimePeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audit_logs.get_audit_logs(
                time_period=GetAuditsRequestTimePeriod.DAY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_audit_logs(time_period=time_period, request_options=request_options)
        return _response.data
