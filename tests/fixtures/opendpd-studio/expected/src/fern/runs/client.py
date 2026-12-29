

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.artifact_manifest import ArtifactManifest
from ..types.experiment_config import ExperimentConfig
from ..types.history_point import HistoryPoint
from ..types.log_page import LogPage
from ..types.model_download_info import ModelDownloadInfo
from ..types.resolved_experiment_config import ResolvedExperimentConfig
from ..types.run_count import RunCount
from ..types.run_lineage import RunLineage
from ..types.run_status import RunStatus
from ..types.run_view import RunView
from .raw_client import AsyncRawRunsClient, RawRunsClient


OMIT = typing.cast(typing.Any, ...)


class RunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRunsClient
        """
        return self._raw_client

    def runs_list(
        self,
        *,
        status: typing.Optional[RunStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RunView]:
        """
        One page of runs, newest first; ``q`` is a case-insensitive substring search over id, name, dataset and model.

        Parameters
        ----------
        status : typing.Optional[RunStatus]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        q : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunView]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_list()
        """
        _response = self._raw_client.runs_list(
            status=status, limit=limit, offset=offset, q=q, request_options=request_options
        )
        return _response.data

    def runs_submit(
        self,
        *,
        config: ExperimentConfig,
        idempotency_key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunView:
        """
        Parameters
        ----------
        config : ExperimentConfig

        idempotency_key : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        from fern import DatasetRef, ExperimentConfig, FernApi, ModelSpec, TaskType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_submit(
            config=ExperimentConfig(
                dataset=DatasetRef(
                    id="id",
                ),
                model=ModelSpec(
                    key="key",
                ),
                task=TaskType.TRAIN_PA,
            ),
        )
        """
        _response = self._raw_client.runs_submit(
            config=config, idempotency_key=idempotency_key, name=name, request_options=request_options
        )
        return _response.data

    def runs_count(
        self,
        *,
        status: typing.Optional[RunStatus] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunCount:
        """
        How many runs match the same filters as the listing (for paging).

        Parameters
        ----------
        status : typing.Optional[RunStatus]

        q : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCount
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_count()
        """
        _response = self._raw_client.runs_count(status=status, q=q, request_options=request_options)
        return _response.data

    def runs_get(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_get(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_get(run_id, request_options=request_options)
        return _response.data

    def runs_artifacts(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArtifactManifest:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactManifest
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_artifacts(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_artifacts(run_id, request_options=request_options)
        return _response.data

    def runs_cancel(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_cancel(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_cancel(run_id, request_options=request_options)
        return _response.data

    def run_checkpoint(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelDownloadInfo:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDownloadInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.run_checkpoint(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_checkpoint(run_id, request_options=request_options)
        return _response.data

    def run_checkpoint_download(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        run_id : str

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
        client.runs.run_checkpoint_download(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_checkpoint_download(run_id, request_options=request_options)
        return _response.data

    def runs_config(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedExperimentConfig:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedExperimentConfig
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_config(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_config(run_id, request_options=request_options)
        return _response.data

    def runs_history(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HistoryPoint]:
        """
        Per-epoch validation / test metrics from the run's history log (the same shape as `metric` events).

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HistoryPoint]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_history(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_history(run_id, request_options=request_options)
        return _response.data

    def runs_lineage(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunLineage:
        """
        The experiment graph around a run: PA surrogate, DPD model and retry links with the checkpoint hashes used.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunLineage
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_lineage(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_lineage(run_id, request_options=request_options)
        return _response.data

    def runs_live(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Latest bounded display snapshot; the worker alone computes the plots.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_live(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_live(run_id, request_options=request_options)
        return _response.data

    def runs_logs(
        self,
        run_id: str,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        tail: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogPage:
        """
        Page through logs/worker.log by byte offset (safe for very large logs).

        A trailing line without newline is returned only once the run has finished
        (while running it may still be written).

        Parameters
        ----------
        run_id : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        tail : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogPage
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_logs(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_logs(
            run_id, offset=offset, limit=limit, tail=tail, request_options=request_options
        )
        return _response.data

    def runs_retry(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.runs.runs_retry(
            run_id="run_id",
        )
        """
        _response = self._raw_client.runs_retry(run_id, request_options=request_options)
        return _response.data


class AsyncRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRunsClient
        """
        return self._raw_client

    async def runs_list(
        self,
        *,
        status: typing.Optional[RunStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RunView]:
        """
        One page of runs, newest first; ``q`` is a case-insensitive substring search over id, name, dataset and model.

        Parameters
        ----------
        status : typing.Optional[RunStatus]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        q : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunView]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_list(
            status=status, limit=limit, offset=offset, q=q, request_options=request_options
        )
        return _response.data

    async def runs_submit(
        self,
        *,
        config: ExperimentConfig,
        idempotency_key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunView:
        """
        Parameters
        ----------
        config : ExperimentConfig

        idempotency_key : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DatasetRef, ExperimentConfig, ModelSpec, TaskType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_submit(
                config=ExperimentConfig(
                    dataset=DatasetRef(
                        id="id",
                    ),
                    model=ModelSpec(
                        key="key",
                    ),
                    task=TaskType.TRAIN_PA,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_submit(
            config=config, idempotency_key=idempotency_key, name=name, request_options=request_options
        )
        return _response.data

    async def runs_count(
        self,
        *,
        status: typing.Optional[RunStatus] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunCount:
        """
        How many runs match the same filters as the listing (for paging).

        Parameters
        ----------
        status : typing.Optional[RunStatus]

        q : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCount
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_count(status=status, q=q, request_options=request_options)
        return _response.data

    async def runs_get(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_get(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_get(run_id, request_options=request_options)
        return _response.data

    async def runs_artifacts(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArtifactManifest:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_artifacts(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_artifacts(run_id, request_options=request_options)
        return _response.data

    async def runs_cancel(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_cancel(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_cancel(run_id, request_options=request_options)
        return _response.data

    async def run_checkpoint(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelDownloadInfo:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDownloadInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.run_checkpoint(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_checkpoint(run_id, request_options=request_options)
        return _response.data

    async def run_checkpoint_download(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        run_id : str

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
            await client.runs.run_checkpoint_download(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_checkpoint_download(run_id, request_options=request_options)
        return _response.data

    async def runs_config(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedExperimentConfig:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedExperimentConfig
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_config(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_config(run_id, request_options=request_options)
        return _response.data

    async def runs_history(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HistoryPoint]:
        """
        Per-epoch validation / test metrics from the run's history log (the same shape as `metric` events).

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HistoryPoint]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_history(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_history(run_id, request_options=request_options)
        return _response.data

    async def runs_lineage(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunLineage:
        """
        The experiment graph around a run: PA surrogate, DPD model and retry links with the checkpoint hashes used.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunLineage
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_lineage(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_lineage(run_id, request_options=request_options)
        return _response.data

    async def runs_live(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Latest bounded display snapshot; the worker alone computes the plots.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_live(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_live(run_id, request_options=request_options)
        return _response.data

    async def runs_logs(
        self,
        run_id: str,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        tail: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LogPage:
        """
        Page through logs/worker.log by byte offset (safe for very large logs).

        A trailing line without newline is returned only once the run has finished
        (while running it may still be written).

        Parameters
        ----------
        run_id : str

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        tail : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogPage
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_logs(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_logs(
            run_id, offset=offset, limit=limit, tail=tail, request_options=request_options
        )
        return _response.data

    async def runs_retry(self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RunView:
        """
        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunView
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.runs.runs_retry(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runs_retry(run_id, request_options=request_options)
        return _response.data
