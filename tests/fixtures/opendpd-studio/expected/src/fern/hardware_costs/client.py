

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cost_attachment import CostAttachment
from ..types.cost_values import CostValues
from ..types.hardware_cost_entry import HardwareCostEntry
from ..types.hardware_cost_report import HardwareCostReport
from ..types.precision_module import PrecisionModule
from .raw_client import AsyncRawHardwareCostsClient, RawHardwareCostsClient
from .types.hardware_cost_draft_source_kind import HardwareCostDraftSourceKind


OMIT = typing.cast(typing.Any, ...)


class HardwareCostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHardwareCostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHardwareCostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHardwareCostsClient
        """
        return self._raw_client

    def costs(
        self,
        *,
        runs: str,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HardwareCostReport:
        """
        Parameters
        ----------
        runs : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HardwareCostReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.hardware_costs.costs(
            runs="runs",
        )
        """
        _response = self._raw_client.costs(runs=runs, profile=profile, request_options=request_options)
        return _response.data

    def record(
        self,
        *,
        activity: str,
        batch_size: int,
        boundary: str,
        precision: typing.Sequence[PrecisionModule],
        profile_id: str,
        report_sha256: str,
        run_id: str,
        source_kind: HardwareCostDraftSourceKind,
        target: str,
        title: str,
        values: CostValues,
        clock_hz: typing.Optional[float] = OMIT,
        notes: typing.Optional[str] = OMIT,
        process: typing.Optional[str] = OMIT,
        synthetic: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HardwareCostEntry:
        """
        Parameters
        ----------
        activity : str

        batch_size : int

        boundary : str

        precision : typing.Sequence[PrecisionModule]

        profile_id : str

        report_sha256 : str

        run_id : str

        source_kind : HardwareCostDraftSourceKind

        target : str

        title : str

        values : CostValues

        clock_hz : typing.Optional[float]

        notes : typing.Optional[str]

        process : typing.Optional[str]

        synthetic : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HardwareCostEntry
            Successful Response

        Examples
        --------
        from fern.hardware_costs import HardwareCostDraftSourceKind

        from fern import CostValues, FernApi, PrecisionModule

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.hardware_costs.record(
            activity="activity",
            batch_size=1,
            boundary="boundary",
            precision=[
                PrecisionModule(
                    format="format",
                    module="module",
                )
            ],
            profile_id="profile_id",
            report_sha256="report_sha256",
            run_id="run_id",
            source_kind=HardwareCostDraftSourceKind.OPERATION_COUNT,
            target="target",
            title="title",
            values=CostValues(),
        )
        """
        _response = self._raw_client.record(
            activity=activity,
            batch_size=batch_size,
            boundary=boundary,
            precision=precision,
            profile_id=profile_id,
            report_sha256=report_sha256,
            run_id=run_id,
            source_kind=source_kind,
            target=target,
            title=title,
            values=values,
            clock_hz=clock_hz,
            notes=notes,
            process=process,
            synthetic=synthetic,
            request_options=request_options,
        )
        return _response.data

    def upload(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> CostAttachment:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CostAttachment
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.hardware_costs.upload()
        """
        _response = self._raw_client.upload(file=file, request_options=request_options)
        return _response.data

    def download(self, digest: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        digest : str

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
        client.hardware_costs.download(
            digest="digest",
        )
        """
        _response = self._raw_client.download(digest, request_options=request_options)
        return _response.data


class AsyncHardwareCostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHardwareCostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHardwareCostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHardwareCostsClient
        """
        return self._raw_client

    async def costs(
        self,
        *,
        runs: str,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HardwareCostReport:
        """
        Parameters
        ----------
        runs : str

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HardwareCostReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.hardware_costs.costs(
                runs="runs",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.costs(runs=runs, profile=profile, request_options=request_options)
        return _response.data

    async def record(
        self,
        *,
        activity: str,
        batch_size: int,
        boundary: str,
        precision: typing.Sequence[PrecisionModule],
        profile_id: str,
        report_sha256: str,
        run_id: str,
        source_kind: HardwareCostDraftSourceKind,
        target: str,
        title: str,
        values: CostValues,
        clock_hz: typing.Optional[float] = OMIT,
        notes: typing.Optional[str] = OMIT,
        process: typing.Optional[str] = OMIT,
        synthetic: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HardwareCostEntry:
        """
        Parameters
        ----------
        activity : str

        batch_size : int

        boundary : str

        precision : typing.Sequence[PrecisionModule]

        profile_id : str

        report_sha256 : str

        run_id : str

        source_kind : HardwareCostDraftSourceKind

        target : str

        title : str

        values : CostValues

        clock_hz : typing.Optional[float]

        notes : typing.Optional[str]

        process : typing.Optional[str]

        synthetic : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HardwareCostEntry
            Successful Response

        Examples
        --------
        import asyncio

        from fern.hardware_costs import HardwareCostDraftSourceKind

        from fern import AsyncFernApi, CostValues, PrecisionModule

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.hardware_costs.record(
                activity="activity",
                batch_size=1,
                boundary="boundary",
                precision=[
                    PrecisionModule(
                        format="format",
                        module="module",
                    )
                ],
                profile_id="profile_id",
                report_sha256="report_sha256",
                run_id="run_id",
                source_kind=HardwareCostDraftSourceKind.OPERATION_COUNT,
                target="target",
                title="title",
                values=CostValues(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record(
            activity=activity,
            batch_size=batch_size,
            boundary=boundary,
            precision=precision,
            profile_id=profile_id,
            report_sha256=report_sha256,
            run_id=run_id,
            source_kind=source_kind,
            target=target,
            title=title,
            values=values,
            clock_hz=clock_hz,
            notes=notes,
            process=process,
            synthetic=synthetic,
            request_options=request_options,
        )
        return _response.data

    async def upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> CostAttachment:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CostAttachment
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.hardware_costs.upload()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload(file=file, request_options=request_options)
        return _response.data

    async def download(self, digest: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        digest : str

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
            await client.hardware_costs.download(
                digest="digest",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download(digest, request_options=request_options)
        return _response.data
