

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.condition import Condition
from ..types.condition_audit import ConditionAudit
from ..types.condition_set import ConditionSet
from ..types.dataset_ref import DatasetRef
from ..types.sweep_draft_device import SweepDraftDevice
from ..types.sweep_draft_mode import SweepDraftMode
from ..types.sweep_draft_protocol_id import SweepDraftProtocolId
from ..types.sweep_draft_tasks_item import SweepDraftTasksItem
from ..types.sweep_method import SweepMethod
from ..types.sweep_preview import SweepPreview
from ..types.sweep_record import SweepRecord
from ..types.sweep_report import SweepReport
from .raw_client import AsyncRawSweepsClient, RawSweepsClient


OMIT = typing.cast(typing.Any, ...)


class SweepsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSweepsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSweepsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSweepsClient
        """
        return self._raw_client

    def sweeps_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SweepRecord]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SweepRecord]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_list()
        """
        _response = self._raw_client.sweeps_list(request_options=request_options)
        return _response.data

    def sweeps_create(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepRecord:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        from fern import FernApi, SweepDraftMode, SweepMethod

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_create(
            methods=[
                SweepMethod(
                    entry_id="entry_id",
                )
            ],
            mode=SweepDraftMode.SAME_CONDITION,
            title="title",
        )
        """
        _response = self._raw_client.sweeps_create(
            methods=methods,
            mode=mode,
            title=title,
            budgets=budgets,
            condition_set=condition_set,
            dataset=dataset,
            device=device,
            fixed_pa_run_id=fixed_pa_run_id,
            max_runs=max_runs,
            max_wall_clock_seconds=max_wall_clock_seconds,
            metric_profile_id=metric_profile_id,
            protocol_id=protocol_id,
            seeds=seeds,
            tasks=tasks,
            request_options=request_options,
        )
        return _response.data

    def conditions_validate(
        self,
        *,
        conditions: typing.Sequence[Condition],
        device: str,
        dimension: str,
        set_id: str,
        card_sha256: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        held_out_policy: typing.Optional[str] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ConditionAudit]:
        """
        Parameters
        ----------
        conditions : typing.Sequence[Condition]

        device : str

        dimension : str

        set_id : str

        card_sha256 : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        held_out_policy : typing.Optional[str]

        schema_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ConditionAudit]
            Successful Response

        Examples
        --------
        from fern import Condition, ConditionRole, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.conditions_validate(
            conditions=[
                Condition(
                    capture_batch="capture_batch",
                    condition_id="condition_id",
                    dataset_id="dataset_id",
                    role=ConditionRole.SOURCE,
                )
            ],
            device="device",
            dimension="dimension",
            set_id="set_id",
        )
        """
        _response = self._raw_client.conditions_validate(
            conditions=conditions,
            device=device,
            dimension=dimension,
            set_id=set_id,
            card_sha256=card_sha256,
            created_at=created_at,
            held_out_policy=held_out_policy,
            schema_version=schema_version,
            request_options=request_options,
        )
        return _response.data

    def sweep_preview(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepPreview:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepPreview
            Successful Response

        Examples
        --------
        from fern import FernApi, SweepDraftMode, SweepMethod

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweep_preview(
            methods=[
                SweepMethod(
                    entry_id="entry_id",
                )
            ],
            mode=SweepDraftMode.SAME_CONDITION,
            title="title",
        )
        """
        _response = self._raw_client.sweep_preview(
            methods=methods,
            mode=mode,
            title=title,
            budgets=budgets,
            condition_set=condition_set,
            dataset=dataset,
            device=device,
            fixed_pa_run_id=fixed_pa_run_id,
            max_runs=max_runs,
            max_wall_clock_seconds=max_wall_clock_seconds,
            metric_profile_id=metric_profile_id,
            protocol_id=protocol_id,
            seeds=seeds,
            tasks=tasks,
            request_options=request_options,
        )
        return _response.data

    def sweeps_get(self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_get(
            sweep_id="sweep_id",
        )
        """
        _response = self._raw_client.sweeps_get(sweep_id, request_options=request_options)
        return _response.data

    def sweeps_cancel(self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_cancel(
            sweep_id="sweep_id",
        )
        """
        _response = self._raw_client.sweeps_cancel(sweep_id, request_options=request_options)
        return _response.data

    def sweeps_report(self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SweepReport:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_report(
            sweep_id="sweep_id",
        )
        """
        _response = self._raw_client.sweeps_report(sweep_id, request_options=request_options)
        return _response.data

    def sweeps_start(
        self,
        sweep_id: str,
        *,
        resume_failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        resume_failed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sweeps.sweeps_start(
            sweep_id="sweep_id",
        )
        """
        _response = self._raw_client.sweeps_start(
            sweep_id, resume_failed=resume_failed, request_options=request_options
        )
        return _response.data


class AsyncSweepsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSweepsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSweepsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSweepsClient
        """
        return self._raw_client

    async def sweeps_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SweepRecord]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SweepRecord]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_list(request_options=request_options)
        return _response.data

    async def sweeps_create(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepRecord:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SweepDraftMode, SweepMethod

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_create(
                methods=[
                    SweepMethod(
                        entry_id="entry_id",
                    )
                ],
                mode=SweepDraftMode.SAME_CONDITION,
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_create(
            methods=methods,
            mode=mode,
            title=title,
            budgets=budgets,
            condition_set=condition_set,
            dataset=dataset,
            device=device,
            fixed_pa_run_id=fixed_pa_run_id,
            max_runs=max_runs,
            max_wall_clock_seconds=max_wall_clock_seconds,
            metric_profile_id=metric_profile_id,
            protocol_id=protocol_id,
            seeds=seeds,
            tasks=tasks,
            request_options=request_options,
        )
        return _response.data

    async def conditions_validate(
        self,
        *,
        conditions: typing.Sequence[Condition],
        device: str,
        dimension: str,
        set_id: str,
        card_sha256: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        held_out_policy: typing.Optional[str] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ConditionAudit]:
        """
        Parameters
        ----------
        conditions : typing.Sequence[Condition]

        device : str

        dimension : str

        set_id : str

        card_sha256 : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        held_out_policy : typing.Optional[str]

        schema_version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ConditionAudit]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Condition, ConditionRole

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.conditions_validate(
                conditions=[
                    Condition(
                        capture_batch="capture_batch",
                        condition_id="condition_id",
                        dataset_id="dataset_id",
                        role=ConditionRole.SOURCE,
                    )
                ],
                device="device",
                dimension="dimension",
                set_id="set_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.conditions_validate(
            conditions=conditions,
            device=device,
            dimension=dimension,
            set_id=set_id,
            card_sha256=card_sha256,
            created_at=created_at,
            held_out_policy=held_out_policy,
            schema_version=schema_version,
            request_options=request_options,
        )
        return _response.data

    async def sweep_preview(
        self,
        *,
        methods: typing.Sequence[SweepMethod],
        mode: SweepDraftMode,
        title: str,
        budgets: typing.Optional[typing.Sequence[int]] = OMIT,
        condition_set: typing.Optional[ConditionSet] = OMIT,
        dataset: typing.Optional[DatasetRef] = OMIT,
        device: typing.Optional[SweepDraftDevice] = OMIT,
        fixed_pa_run_id: typing.Optional[str] = OMIT,
        max_runs: typing.Optional[int] = OMIT,
        max_wall_clock_seconds: typing.Optional[int] = OMIT,
        metric_profile_id: typing.Optional[str] = OMIT,
        protocol_id: typing.Optional[SweepDraftProtocolId] = OMIT,
        seeds: typing.Optional[typing.Sequence[int]] = OMIT,
        tasks: typing.Optional[typing.Sequence[SweepDraftTasksItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepPreview:
        """
        Parameters
        ----------
        methods : typing.Sequence[SweepMethod]

        mode : SweepDraftMode

        title : str

        budgets : typing.Optional[typing.Sequence[int]]

        condition_set : typing.Optional[ConditionSet]

        dataset : typing.Optional[DatasetRef]

        device : typing.Optional[SweepDraftDevice]

        fixed_pa_run_id : typing.Optional[str]

        max_runs : typing.Optional[int]

        max_wall_clock_seconds : typing.Optional[int]

        metric_profile_id : typing.Optional[str]

        protocol_id : typing.Optional[SweepDraftProtocolId]

        seeds : typing.Optional[typing.Sequence[int]]

        tasks : typing.Optional[typing.Sequence[SweepDraftTasksItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepPreview
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SweepDraftMode, SweepMethod

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweep_preview(
                methods=[
                    SweepMethod(
                        entry_id="entry_id",
                    )
                ],
                mode=SweepDraftMode.SAME_CONDITION,
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweep_preview(
            methods=methods,
            mode=mode,
            title=title,
            budgets=budgets,
            condition_set=condition_set,
            dataset=dataset,
            device=device,
            fixed_pa_run_id=fixed_pa_run_id,
            max_runs=max_runs,
            max_wall_clock_seconds=max_wall_clock_seconds,
            metric_profile_id=metric_profile_id,
            protocol_id=protocol_id,
            seeds=seeds,
            tasks=tasks,
            request_options=request_options,
        )
        return _response.data

    async def sweeps_get(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_get(
                sweep_id="sweep_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_get(sweep_id, request_options=request_options)
        return _response.data

    async def sweeps_cancel(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_cancel(
                sweep_id="sweep_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_cancel(sweep_id, request_options=request_options)
        return _response.data

    async def sweeps_report(
        self, sweep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SweepReport:
        """
        Parameters
        ----------
        sweep_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_report(
                sweep_id="sweep_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_report(sweep_id, request_options=request_options)
        return _response.data

    async def sweeps_start(
        self,
        sweep_id: str,
        *,
        resume_failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SweepRecord:
        """
        Parameters
        ----------
        sweep_id : str

        resume_failed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SweepRecord
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sweeps.sweeps_start(
                sweep_id="sweep_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sweeps_start(
            sweep_id, resume_failed=resume_failed, request_options=request_options
        )
        return _response.data
