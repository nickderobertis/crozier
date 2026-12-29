

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workflow_log_entry_dto import WorkflowLogEntryDto
from ..types.workflow_response_dto import WorkflowResponseDto
from ..types.workflow_result import WorkflowResult
from ..types.workflow_share_response_dto import WorkflowShareResponseDto
from ..types.workflow_step_dto import WorkflowStepDto
from ..types.workflow_trigger import WorkflowTrigger
from ..types.workflow_trigger_response_dto import WorkflowTriggerResponseDto
from .raw_client import AsyncRawWorkflowsClient, RawWorkflowsClient


OMIT = typing.cast(typing.Any, ...)


class WorkflowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowsClient
        """
        return self._raw_client

    def search_workflows(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        logging: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WorkflowResponseDto]:
        """
        Retrieve a list of workflows available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        id : typing.Optional[str]
            Workflow ID

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.search_workflows()
        """
        _response = self._raw_client.search_workflows(
            description=description,
            enabled=enabled,
            id=id,
            logging=logging,
            name=name,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    def create_workflow(
        self,
        *,
        trigger: WorkflowTrigger,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponseDto:
        """
        Create a new workflow, the workflow can also be created with empty filters and actions.

        Parameters
        ----------
        trigger : WorkflowTrigger
            Workflow trigger type

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        from fern import FernApi, WorkflowTrigger

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.create_workflow(
            trigger=WorkflowTrigger.ASSET_CREATE,
        )
        """
        _response = self._raw_client.create_workflow(
            trigger=trigger,
            description=description,
            enabled=enabled,
            logging=logging,
            name=name,
            steps=steps,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_triggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[WorkflowTriggerResponseDto]:
        """
        Retrieve a list of all available workflow triggers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowTriggerResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow_triggers()
        """
        _response = self._raw_client.get_workflow_triggers(request_options=request_options)
        return _response.data

    def get_workflow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WorkflowResponseDto:
        """
        Retrieve information about a specific workflow by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow(id, request_options=request_options)
        return _response.data

    def update_workflow(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        trigger: typing.Optional[WorkflowTrigger] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponseDto:
        """
        Update the information of a specific workflow by its ID. This endpoint can be used to update the workflow name, description, trigger type, filters and actions order, etc.

        Parameters
        ----------
        id : str

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.update_workflow(
            id="id",
        )
        """
        _response = self._raw_client.update_workflow(
            id,
            description=description,
            enabled=enabled,
            logging=logging,
            name=name,
            steps=steps,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    def delete_workflow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a workflow by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.delete_workflow(
            id="id",
        )
        """
        _response = self._raw_client.delete_workflow(id, request_options=request_options)
        return _response.data

    def get_workflow_logs(
        self,
        id: str,
        *,
        before: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        result: typing.Optional[WorkflowResult] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WorkflowLogEntryDto]:
        """
        Retrieve logs of a workflows runs by ID

        Parameters
        ----------
        id : str

        before : typing.Optional[dt.datetime]
            Filter by runs before a date/time

        limit : typing.Optional[int]
            Maximum number of logs

        result : typing.Optional[WorkflowResult]
            Filter by run result

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowLogEntryDto]


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow_logs(
            id="id",
            before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
        )
        """
        _response = self._raw_client.get_workflow_logs(
            id, before=before, limit=limit, result=result, request_options=request_options
        )
        return _response.data

    def get_workflow_for_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowShareResponseDto:
        """
        Retrieve a workflow details without ids, default values, etc.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowShareResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow_for_share(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow_for_share(id, request_options=request_options)
        return _response.data


class AsyncWorkflowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowsClient
        """
        return self._raw_client

    async def search_workflows(
        self,
        *,
        description: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        logging: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        trigger: typing.Optional[WorkflowTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WorkflowResponseDto]:
        """
        Retrieve a list of workflows available to the authenticated user.

        Parameters
        ----------
        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        id : typing.Optional[str]
            Workflow ID

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.search_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_workflows(
            description=description,
            enabled=enabled,
            id=id,
            logging=logging,
            name=name,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    async def create_workflow(
        self,
        *,
        trigger: WorkflowTrigger,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponseDto:
        """
        Create a new workflow, the workflow can also be created with empty filters and actions.

        Parameters
        ----------
        trigger : WorkflowTrigger
            Workflow trigger type

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WorkflowTrigger

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.create_workflow(
                trigger=WorkflowTrigger.ASSET_CREATE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_workflow(
            trigger=trigger,
            description=description,
            enabled=enabled,
            logging=logging,
            name=name,
            steps=steps,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_triggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[WorkflowTriggerResponseDto]:
        """
        Retrieve a list of all available workflow triggers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowTriggerResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow_triggers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_triggers(request_options=request_options)
        return _response.data

    async def get_workflow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowResponseDto:
        """
        Retrieve information about a specific workflow by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow(id, request_options=request_options)
        return _response.data

    async def update_workflow(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        logging: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        steps: typing.Optional[typing.Sequence[WorkflowStepDto]] = OMIT,
        trigger: typing.Optional[WorkflowTrigger] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResponseDto:
        """
        Update the information of a specific workflow by its ID. This endpoint can be used to update the workflow name, description, trigger type, filters and actions order, etc.

        Parameters
        ----------
        id : str

        description : typing.Optional[str]
            Workflow description

        enabled : typing.Optional[bool]
            Workflow enabled

        logging : typing.Optional[bool]
            Workflow logs run results

        name : typing.Optional[str]
            Workflow name

        steps : typing.Optional[typing.Sequence[WorkflowStepDto]]

        trigger : typing.Optional[WorkflowTrigger]
            Workflow trigger type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.update_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workflow(
            id,
            description=description,
            enabled=enabled,
            logging=logging,
            name=name,
            steps=steps,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    async def delete_workflow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a workflow by its ID.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.delete_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow(id, request_options=request_options)
        return _response.data

    async def get_workflow_logs(
        self,
        id: str,
        *,
        before: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        result: typing.Optional[WorkflowResult] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WorkflowLogEntryDto]:
        """
        Retrieve logs of a workflows runs by ID

        Parameters
        ----------
        id : str

        before : typing.Optional[dt.datetime]
            Filter by runs before a date/time

        limit : typing.Optional[int]
            Maximum number of logs

        result : typing.Optional[WorkflowResult]
            Filter by run result

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WorkflowLogEntryDto]


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow_logs(
                id="id",
                before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_logs(
            id, before=before, limit=limit, result=result, request_options=request_options
        )
        return _response.data

    async def get_workflow_for_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowShareResponseDto:
        """
        Retrieve a workflow details without ids, default values, etc.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowShareResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow_for_share(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_for_share(id, request_options=request_options)
        return _response.data
