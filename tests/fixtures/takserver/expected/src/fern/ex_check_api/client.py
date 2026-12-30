

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawExCheckApiClient, RawExCheckApiClient
from .types.create_checklist_request_default_role import CreateChecklistRequestDefaultRole
from .types.start_checklist_request_default_role import StartChecklistRequestDefaultRole


OMIT = typing.cast(typing.Any, ...)


class ExCheckApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExCheckApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExCheckApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExCheckApiClient
        """
        return self._raw_client

    def get_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_template_task(
            template_uid="templateUid",
            task_uid="taskUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_template_task(
            template_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def add_edit_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.add_edit_template_task(
            template_uid="templateUid",
            task_uid="taskUid",
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.add_edit_template_task(
            template_uid, task_uid, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    def delete_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.delete_template_task(
            template_uid="templateUid",
            task_uid="taskUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_template_task(
            template_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_checklist_task(
            checklist_uid="checklistUid",
            task_uid="taskUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def add_edit_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.add_edit_checklist_task(
            checklist_uid="checklistUid",
            task_uid="taskUid",
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.add_edit_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    def delete_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.delete_checklist_task(
            checklist_uid="checklistUid",
            task_uid="taskUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def add_mission_reference_to_checklist(
        self,
        checklist_uid: str,
        mission_name: str,
        *,
        client_uid: str,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        mission_name : str

        client_uid : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.add_mission_reference_to_checklist(
            checklist_uid="checklistUid",
            mission_name="missionName",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.add_mission_reference_to_checklist(
            checklist_uid, mission_name, client_uid=client_uid, password=password, request_options=request_options
        )
        return _response.data

    def remove_mission_reference_from_checklist(
        self,
        checklist_uid: str,
        mission_name: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        mission_name : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.remove_mission_reference_from_checklist(
            checklist_uid="checklistUid",
            mission_name="missionName",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.remove_mission_reference_from_checklist(
            checklist_uid, mission_name, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def start_checklist(
        self,
        template_uid: str,
        *,
        client_uid: str,
        callsign: str,
        name: str,
        description: str,
        start_time: str,
        default_role: typing.Optional[StartChecklistRequestDefaultRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        callsign : str

        name : str

        description : str

        start_time : str

        default_role : typing.Optional[StartChecklistRequestDefaultRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.start_checklist(
            template_uid="templateUid",
            client_uid="clientUid",
            callsign="callsign",
            name="name",
            description="description",
            start_time="startTime",
        )
        """
        _response = self._raw_client.start_checklist(
            template_uid,
            client_uid=client_uid,
            callsign=callsign,
            name=name,
            description=description,
            start_time=start_time,
            default_role=default_role,
            request_options=request_options,
        )
        return _response.data

    def stop_checklist(
        self, checklist_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.stop_checklist(
            checklist_uid="checklistUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.stop_checklist(
            checklist_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def post_template(
        self,
        *,
        client_uid: str,
        callsign: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        description: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        callsign : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.post_template(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.post_template(
            client_uid=client_uid,
            callsign=callsign,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def create_checklist(
        self,
        *,
        client_uid: str,
        request: str,
        default_role: typing.Optional[CreateChecklistRequestDefaultRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request : str

        default_role : typing.Optional[CreateChecklistRequestDefaultRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.create_checklist(
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.create_checklist(
            client_uid=client_uid, request=request, default_role=default_role, request_options=request_options
        )
        return _response.data

    def get_template(
        self, template_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_template(
            template_uid="templateUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_template(template_uid, client_uid=client_uid, request_options=request_options)
        return _response.data

    def delete_template(
        self, template_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.delete_template(
            template_uid="templateUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_template(
            template_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_checklist(
        self,
        checklist_uid: str,
        *,
        client_uid: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : typing.Optional[str]

        secago : typing.Optional[int]

        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_checklist(
            checklist_uid="checklistUid",
        )
        """
        _response = self._raw_client.get_checklist(
            checklist_uid, client_uid=client_uid, secago=secago, token=token, request_options=request_options
        )
        return _response.data

    def delete_checklist(
        self, checklist_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.delete_checklist(
            checklist_uid="checklistUid",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_checklist(
            checklist_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_checklist_status(
        self,
        checklist_uid: str,
        *,
        token: typing.Optional[str] = None,
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        token : typing.Optional[str]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_checklist_status(
            checklist_uid="checklistUid",
        )
        """
        _response = self._raw_client.get_checklist_status(
            checklist_uid, token=token, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_checklist1(self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ex_check_api.get_checklist1(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_checklist1(client_uid=client_uid, request_options=request_options)
        return _response.data


class AsyncExCheckApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExCheckApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExCheckApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExCheckApiClient
        """
        return self._raw_client

    async def get_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_template_task(
                template_uid="templateUid",
                task_uid="taskUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_template_task(
            template_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def add_edit_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.add_edit_template_task(
                template_uid="templateUid",
                task_uid="taskUid",
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_edit_template_task(
            template_uid, task_uid, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    async def delete_template_task(
        self,
        template_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.delete_template_task(
                template_uid="templateUid",
                task_uid="taskUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_template_task(
            template_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_checklist_task(
                checklist_uid="checklistUid",
                task_uid="taskUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def add_edit_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.add_edit_checklist_task(
                checklist_uid="checklistUid",
                task_uid="taskUid",
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_edit_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    async def delete_checklist_task(
        self,
        checklist_uid: str,
        task_uid: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        task_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.delete_checklist_task(
                checklist_uid="checklistUid",
                task_uid="taskUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_checklist_task(
            checklist_uid, task_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def add_mission_reference_to_checklist(
        self,
        checklist_uid: str,
        mission_name: str,
        *,
        client_uid: str,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        mission_name : str

        client_uid : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.add_mission_reference_to_checklist(
                checklist_uid="checklistUid",
                mission_name="missionName",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_mission_reference_to_checklist(
            checklist_uid, mission_name, client_uid=client_uid, password=password, request_options=request_options
        )
        return _response.data

    async def remove_mission_reference_from_checklist(
        self,
        checklist_uid: str,
        mission_name: str,
        *,
        client_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        mission_name : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.remove_mission_reference_from_checklist(
                checklist_uid="checklistUid",
                mission_name="missionName",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_mission_reference_from_checklist(
            checklist_uid, mission_name, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def start_checklist(
        self,
        template_uid: str,
        *,
        client_uid: str,
        callsign: str,
        name: str,
        description: str,
        start_time: str,
        default_role: typing.Optional[StartChecklistRequestDefaultRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        callsign : str

        name : str

        description : str

        start_time : str

        default_role : typing.Optional[StartChecklistRequestDefaultRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.start_checklist(
                template_uid="templateUid",
                client_uid="clientUid",
                callsign="callsign",
                name="name",
                description="description",
                start_time="startTime",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_checklist(
            template_uid,
            client_uid=client_uid,
            callsign=callsign,
            name=name,
            description=description,
            start_time=start_time,
            default_role=default_role,
            request_options=request_options,
        )
        return _response.data

    async def stop_checklist(
        self, checklist_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.stop_checklist(
                checklist_uid="checklistUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_checklist(
            checklist_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def post_template(
        self,
        *,
        client_uid: str,
        callsign: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        description: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        callsign : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.post_template(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_template(
            client_uid=client_uid,
            callsign=callsign,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def create_checklist(
        self,
        *,
        client_uid: str,
        request: str,
        default_role: typing.Optional[CreateChecklistRequestDefaultRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request : str

        default_role : typing.Optional[CreateChecklistRequestDefaultRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.create_checklist(
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_checklist(
            client_uid=client_uid, request=request, default_role=default_role, request_options=request_options
        )
        return _response.data

    async def get_template(
        self, template_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_template(
                template_uid="templateUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_template(
            template_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def delete_template(
        self, template_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        template_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.delete_template(
                template_uid="templateUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_template(
            template_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_checklist(
        self,
        checklist_uid: str,
        *,
        client_uid: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : typing.Optional[str]

        secago : typing.Optional[int]

        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_checklist(
                checklist_uid="checklistUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_checklist(
            checklist_uid, client_uid=client_uid, secago=secago, token=token, request_options=request_options
        )
        return _response.data

    async def delete_checklist(
        self, checklist_uid: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.delete_checklist(
                checklist_uid="checklistUid",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_checklist(
            checklist_uid, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_checklist_status(
        self,
        checklist_uid: str,
        *,
        token: typing.Optional[str] = None,
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        checklist_uid : str

        token : typing.Optional[str]

        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_checklist_status(
                checklist_uid="checklistUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_checklist_status(
            checklist_uid, token=token, client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_checklist1(self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ex_check_api.get_checklist1(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_checklist1(client_uid=client_uid, request_options=request_options)
        return _response.data
