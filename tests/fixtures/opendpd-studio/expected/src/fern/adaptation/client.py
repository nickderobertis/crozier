

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.adaptation_report import AdaptationReport
from ..types.adaptation_report_summary import AdaptationReportSummary
from .raw_client import AsyncRawAdaptationClient, RawAdaptationClient
from .types.adaptation_report_api_v1adaptation_reports_plan_sha_get_request_format import (
    AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat,
)


class AdaptationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdaptationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdaptationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdaptationClient
        """
        return self._raw_client

    def adaptation_reports(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AdaptationReportSummary]:
        """
        Hash-bound adaptation reports stored under <workspace>/adaptation/ (built by `opendpd adaptation report`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AdaptationReportSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.adaptation.adaptation_reports()
        """
        _response = self._raw_client.adaptation_reports(request_options=request_options)
        return _response.data

    def adaptation_report(
        self,
        plan_sha: str,
        *,
        format: typing.Optional[AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdaptationReport:
        """
        One report by its plan hash (the first 12 characters suffice); `format=md` downloads the Markdown rendering.

        Parameters
        ----------
        plan_sha : str

        format : typing.Optional[AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdaptationReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.adaptation.adaptation_report(
            plan_sha="plan_sha",
        )
        """
        _response = self._raw_client.adaptation_report(plan_sha, format=format, request_options=request_options)
        return _response.data


class AsyncAdaptationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdaptationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdaptationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdaptationClient
        """
        return self._raw_client

    async def adaptation_reports(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AdaptationReportSummary]:
        """
        Hash-bound adaptation reports stored under <workspace>/adaptation/ (built by `opendpd adaptation report`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AdaptationReportSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.adaptation.adaptation_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.adaptation_reports(request_options=request_options)
        return _response.data

    async def adaptation_report(
        self,
        plan_sha: str,
        *,
        format: typing.Optional[AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AdaptationReport:
        """
        One report by its plan hash (the first 12 characters suffice); `format=md` downloads the Markdown rendering.

        Parameters
        ----------
        plan_sha : str

        format : typing.Optional[AdaptationReportApiV1AdaptationReportsPlanShaGetRequestFormat]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdaptationReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.adaptation.adaptation_report(
                plan_sha="plan_sha",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.adaptation_report(plan_sha, format=format, request_options=request_options)
        return _response.data
