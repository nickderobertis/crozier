

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task import Task
from ..types.task_full import TaskFull
from ..types.task_status import TaskStatus
from ..types.task_tag import TaskTag
from .raw_client import AsyncRawTaskClient, RawTaskClient


OMIT = typing.cast(typing.Any, ...)


class TaskClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTaskClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTaskClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTaskClient
        """
        return self._raw_client

    def _754a62fd09fd0494c83c627d805f21ed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskFull]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskFull]
            List of tasks

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task._754a62fd09fd0494c83c627d805f21ed()
        """
        _response = self._raw_client._754a62fd09fd0494c83c627d805f21ed(request_options=request_options)
        return _response.data

    def eb95f995c9c045d5cacccbc59501c8c5(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Task created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task.eb95f995c9c045d5cacccbc59501c8c5()
        """
        _response = self._raw_client.eb95f995c9c045d5cacccbc59501c8c5(
            id=id,
            name=name,
            description=description,
            user_id=user_id,
            executor_id=executor_id,
            responde_id=responde_id,
            status_id=status_id,
            priority=priority,
            startline=startline,
            deadline=deadline,
            labor_hours=labor_hours,
            labor_hours_spent=labor_hours_spent,
            tags=tags,
            prev_tasks=prev_tasks,
            next_tasks=next_tasks,
            request_options=request_options,
        )
        return _response.data

    def _0f816bf4f8eb89e28558c084116eb198(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Parameters
        ----------
        id_ : int
            ID of the task to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Task updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task._0f816bf4f8eb89e28558c084116eb198(
            id_=1,
        )
        """
        _response = self._raw_client._0f816bf4f8eb89e28558c084116eb198(
            id_,
            id=id,
            name=name,
            description=description,
            user_id=user_id,
            executor_id=executor_id,
            responde_id=responde_id,
            status_id=status_id,
            priority=priority,
            startline=startline,
            deadline=deadline,
            labor_hours=labor_hours,
            labor_hours_spent=labor_hours_spent,
            tags=tags,
            prev_tasks=prev_tasks,
            next_tasks=next_tasks,
            request_options=request_options,
        )
        return _response.data

    def _7eaddaf190b996a82ddaf2a749ca8411(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the task to be deleted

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
        client.task._7eaddaf190b996a82ddaf2a749ca8411(
            id=1,
        )
        """
        _response = self._raw_client._7eaddaf190b996a82ddaf2a749ca8411(id, request_options=request_options)
        return _response.data

    def _90387240b759c3a6274ba85b4c448f2a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskStatus]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskStatus]
            List of task statuses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task._90387240b759c3a6274ba85b4c448f2a()
        """
        _response = self._raw_client._90387240b759c3a6274ba85b4c448f2a(request_options=request_options)
        return _response.data

    def _5aaf79f3e80f9c0ca300e2a2278a102a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskTag]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskTag]
            List of task tags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task._5aaf79f3e80f9c0ca300e2a2278a102a()
        """
        _response = self._raw_client._5aaf79f3e80f9c0ca300e2a2278a102a(request_options=request_options)
        return _response.data

    def _22ad5df5aaded73ed14012aabbcf5d6e(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskTag:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        color : typing.Optional[str]

        user_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskTag
            Task tag created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.task._22ad5df5aaded73ed14012aabbcf5d6e()
        """
        _response = self._raw_client._22ad5df5aaded73ed14012aabbcf5d6e(
            id=id, name=name, color=color, user_id=user_id, request_options=request_options
        )
        return _response.data

    def d5a930f33976483a08a7bbb3d49f918c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the task tag to be deleted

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
        client.task.d5a930f33976483a08a7bbb3d49f918c(
            id=1,
        )
        """
        _response = self._raw_client.d5a930f33976483a08a7bbb3d49f918c(id, request_options=request_options)
        return _response.data


class AsyncTaskClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTaskClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTaskClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTaskClient
        """
        return self._raw_client

    async def _754a62fd09fd0494c83c627d805f21ed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskFull]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskFull]
            List of tasks

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task._754a62fd09fd0494c83c627d805f21ed()


        asyncio.run(main())
        """
        _response = await self._raw_client._754a62fd09fd0494c83c627d805f21ed(request_options=request_options)
        return _response.data

    async def eb95f995c9c045d5cacccbc59501c8c5(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Task created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task.eb95f995c9c045d5cacccbc59501c8c5()


        asyncio.run(main())
        """
        _response = await self._raw_client.eb95f995c9c045d5cacccbc59501c8c5(
            id=id,
            name=name,
            description=description,
            user_id=user_id,
            executor_id=executor_id,
            responde_id=responde_id,
            status_id=status_id,
            priority=priority,
            startline=startline,
            deadline=deadline,
            labor_hours=labor_hours,
            labor_hours_spent=labor_hours_spent,
            tags=tags,
            prev_tasks=prev_tasks,
            next_tasks=next_tasks,
            request_options=request_options,
        )
        return _response.data

    async def _0f816bf4f8eb89e28558c084116eb198(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        executor_id: typing.Optional[int] = OMIT,
        responde_id: typing.Optional[int] = OMIT,
        status_id: typing.Optional[int] = OMIT,
        priority: typing.Optional[int] = OMIT,
        startline: typing.Optional[dt.datetime] = OMIT,
        deadline: typing.Optional[dt.datetime] = OMIT,
        labor_hours: typing.Optional[int] = OMIT,
        labor_hours_spent: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        prev_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        next_tasks: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Parameters
        ----------
        id_ : int
            ID of the task to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        user_id : typing.Optional[int]

        executor_id : typing.Optional[int]

        responde_id : typing.Optional[int]

        status_id : typing.Optional[int]

        priority : typing.Optional[int]

        startline : typing.Optional[dt.datetime]

        deadline : typing.Optional[dt.datetime]

        labor_hours : typing.Optional[int]

        labor_hours_spent : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[int]]

        prev_tasks : typing.Optional[typing.Sequence[int]]

        next_tasks : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Task updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task._0f816bf4f8eb89e28558c084116eb198(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._0f816bf4f8eb89e28558c084116eb198(
            id_,
            id=id,
            name=name,
            description=description,
            user_id=user_id,
            executor_id=executor_id,
            responde_id=responde_id,
            status_id=status_id,
            priority=priority,
            startline=startline,
            deadline=deadline,
            labor_hours=labor_hours,
            labor_hours_spent=labor_hours_spent,
            tags=tags,
            prev_tasks=prev_tasks,
            next_tasks=next_tasks,
            request_options=request_options,
        )
        return _response.data

    async def _7eaddaf190b996a82ddaf2a749ca8411(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the task to be deleted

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
            await client.task._7eaddaf190b996a82ddaf2a749ca8411(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._7eaddaf190b996a82ddaf2a749ca8411(id, request_options=request_options)
        return _response.data

    async def _90387240b759c3a6274ba85b4c448f2a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskStatus]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskStatus]
            List of task statuses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task._90387240b759c3a6274ba85b4c448f2a()


        asyncio.run(main())
        """
        _response = await self._raw_client._90387240b759c3a6274ba85b4c448f2a(request_options=request_options)
        return _response.data

    async def _5aaf79f3e80f9c0ca300e2a2278a102a(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskTag]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskTag]
            List of task tags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task._5aaf79f3e80f9c0ca300e2a2278a102a()


        asyncio.run(main())
        """
        _response = await self._raw_client._5aaf79f3e80f9c0ca300e2a2278a102a(request_options=request_options)
        return _response.data

    async def _22ad5df5aaded73ed14012aabbcf5d6e(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskTag:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        color : typing.Optional[str]

        user_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskTag
            Task tag created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task._22ad5df5aaded73ed14012aabbcf5d6e()


        asyncio.run(main())
        """
        _response = await self._raw_client._22ad5df5aaded73ed14012aabbcf5d6e(
            id=id, name=name, color=color, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def d5a930f33976483a08a7bbb3d49f918c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the task tag to be deleted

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
            await client.task.d5a930f33976483a08a7bbb3d49f918c(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.d5a930f33976483a08a7bbb3d49f918c(id, request_options=request_options)
        return _response.data
