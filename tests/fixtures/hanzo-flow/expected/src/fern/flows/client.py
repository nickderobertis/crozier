

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.access_type_enum import AccessTypeEnum
from ..types.flow_create import FlowCreate
from ..types.flow_read import FlowRead
from ..types.graph_dump_response_output import GraphDumpResponseOutput
from .raw_client import AsyncRawFlowsClient, RawFlowsClient
from .types.read_flows_api_v1flows_get_response import ReadFlowsApiV1FlowsGetResponse


OMIT = typing.cast(typing.Any, ...)


class FlowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFlowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFlowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFlowsClient
        """
        return self._raw_client

    def read_flows(
        self,
        *,
        remove_example_flows: typing.Optional[bool] = None,
        components_only: typing.Optional[bool] = None,
        get_all: typing.Optional[bool] = None,
        folder_id: typing.Optional[str] = None,
        header_flows: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadFlowsApiV1FlowsGetResponse:
        """
        Retrieve a list of flows with pagination support.

        Args:
            current_user (User): The current authenticated user.
            session (Session): The database session.
            settings_service (SettingsService): The settings service.
            components_only (bool, optional): Whether to return only components. Defaults to False.

            get_all (bool, optional): Whether to return all flows without pagination. Defaults to True.
            **This field must be True because of backward compatibility with the frontend - Release: 1.0.20**

            folder_id (UUID, optional): The project ID. Defaults to None.
            params (Params): Pagination parameters.
            remove_example_flows (bool, optional): Whether to remove example flows. Defaults to False.
            header_flows (bool, optional): Whether to return only specific headers of the flows. Defaults to False.

        Returns:
            list[FlowRead] | Page[FlowRead] | list[FlowHeader]
            A list of flows or a paginated response containing the list of flows or a list of flow headers.

        Parameters
        ----------
        remove_example_flows : typing.Optional[bool]

        components_only : typing.Optional[bool]

        get_all : typing.Optional[bool]

        folder_id : typing.Optional[str]

        header_flows : typing.Optional[bool]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadFlowsApiV1FlowsGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.read_flows()
        """
        _response = self._raw_client.read_flows(
            remove_example_flows=remove_example_flows,
            components_only=components_only,
            get_all=get_all,
            folder_id=folder_id,
            header_flows=header_flows,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    def create_flow(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        icon_bg_color: typing.Optional[str] = OMIT,
        gradient: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        webhook: typing.Optional[bool] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FlowRead:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        icon : typing.Optional[str]

        icon_bg_color : typing.Optional[str]

        gradient : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        is_component : typing.Optional[bool]

        updated_at : typing.Optional[dt.datetime]

        webhook : typing.Optional[bool]
            Can be used on the webhook endpoint

        endpoint_name : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        locked : typing.Optional[bool]

        mcp_enabled : typing.Optional[bool]
            Can be exposed in the MCP server

        action_name : typing.Optional[str]
            The name of the action associated with the flow

        action_description : typing.Optional[str]
            The description of the action associated with the flow

        access_type : typing.Optional[AccessTypeEnum]

        user_id : typing.Optional[str]

        folder_id : typing.Optional[str]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.create_flow(
            name="name",
        )
        """
        _response = self._raw_client.create_flow(
            name=name,
            description=description,
            icon=icon,
            icon_bg_color=icon_bg_color,
            gradient=gradient,
            data=data,
            is_component=is_component,
            updated_at=updated_at,
            webhook=webhook,
            endpoint_name=endpoint_name,
            tags=tags,
            locked=locked,
            mcp_enabled=mcp_enabled,
            action_name=action_name,
            action_description=action_description,
            access_type=access_type,
            user_id=user_id,
            folder_id=folder_id,
            fs_path=fs_path,
            request_options=request_options,
        )
        return _response.data

    def delete_multiple_flows(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete multiple flows by their IDs.

        Args:
            flow_ids (List[str]): The list of flow IDs to delete.
            user (User, optional): The user making the request. Defaults to the current active user.
            db (Session, optional): The database session.

        Returns:
            dict: A dictionary containing the number of flows deleted.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.delete_multiple_flows(
            request=["string"],
        )
        """
        _response = self._raw_client.delete_multiple_flows(request=request, request_options=request_options)
        return _response.data

    def read_flow(self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> FlowRead:
        """
        Read a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.read_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.read_flow(flow_id, request_options=request_options)
        return _response.data

    def delete_flow(self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a flow.

        Parameters
        ----------
        flow_id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.delete_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.delete_flow(flow_id, request_options=request_options)
        return _response.data

    def update_flow(
        self,
        flow_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FlowRead:
        """
        Update a flow.

        Parameters
        ----------
        flow_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        folder_id : typing.Optional[str]

        endpoint_name : typing.Optional[str]

        mcp_enabled : typing.Optional[bool]

        locked : typing.Optional[bool]

        action_name : typing.Optional[str]

        action_description : typing.Optional[str]

        access_type : typing.Optional[AccessTypeEnum]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.update_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.update_flow(
            flow_id,
            name=name,
            description=description,
            data=data,
            folder_id=folder_id,
            endpoint_name=endpoint_name,
            mcp_enabled=mcp_enabled,
            locked=locked,
            action_name=action_name,
            action_description=action_description,
            access_type=access_type,
            fs_path=fs_path,
            request_options=request_options,
        )
        return _response.data

    def read_public_flow(self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> FlowRead:
        """
        Read a public flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.read_public_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.read_public_flow(flow_id, request_options=request_options)
        return _response.data

    def create_flows(
        self, *, flows: typing.Sequence[FlowCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Create multiple new flows.

        Parameters
        ----------
        flows : typing.Sequence[FlowCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        from fern import FernApi, FlowCreate

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.create_flows(
            flows=[
                FlowCreate(
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.create_flows(flows=flows, request_options=request_options)
        return _response.data

    def upload_file(
        self,
        *,
        file: core.File,
        folder_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FlowRead]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        folder_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.upload_file()
        """
        _response = self._raw_client.upload_file(file=file, folder_id=folder_id, request_options=request_options)
        return _response.data

    def download_multiple_file(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download all flows as a zip file.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.download_multiple_file(
            request=["string"],
        )
        """
        _response = self._raw_client.download_multiple_file(request=request, request_options=request_options)
        return _response.data

    def read_basic_examples(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FlowRead]:
        """
        Retrieve a list of basic example flows.

        Args:
            session (Session): The database session.

        Returns:
            list[FlowRead]: A list of basic example flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.read_basic_examples()
        """
        _response = self._raw_client.read_basic_examples(request_options=request_options)
        return _response.data

    def get_starter_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GraphDumpResponseOutput]:
        """
        Get a list of starter projects.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GraphDumpResponseOutput]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.flows.get_starter_projects()
        """
        _response = self._raw_client.get_starter_projects(request_options=request_options)
        return _response.data


class AsyncFlowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFlowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFlowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFlowsClient
        """
        return self._raw_client

    async def read_flows(
        self,
        *,
        remove_example_flows: typing.Optional[bool] = None,
        components_only: typing.Optional[bool] = None,
        get_all: typing.Optional[bool] = None,
        folder_id: typing.Optional[str] = None,
        header_flows: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadFlowsApiV1FlowsGetResponse:
        """
        Retrieve a list of flows with pagination support.

        Args:
            current_user (User): The current authenticated user.
            session (Session): The database session.
            settings_service (SettingsService): The settings service.
            components_only (bool, optional): Whether to return only components. Defaults to False.

            get_all (bool, optional): Whether to return all flows without pagination. Defaults to True.
            **This field must be True because of backward compatibility with the frontend - Release: 1.0.20**

            folder_id (UUID, optional): The project ID. Defaults to None.
            params (Params): Pagination parameters.
            remove_example_flows (bool, optional): Whether to remove example flows. Defaults to False.
            header_flows (bool, optional): Whether to return only specific headers of the flows. Defaults to False.

        Returns:
            list[FlowRead] | Page[FlowRead] | list[FlowHeader]
            A list of flows or a paginated response containing the list of flows or a list of flow headers.

        Parameters
        ----------
        remove_example_flows : typing.Optional[bool]

        components_only : typing.Optional[bool]

        get_all : typing.Optional[bool]

        folder_id : typing.Optional[str]

        header_flows : typing.Optional[bool]

        page : typing.Optional[int]

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadFlowsApiV1FlowsGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.read_flows()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_flows(
            remove_example_flows=remove_example_flows,
            components_only=components_only,
            get_all=get_all,
            folder_id=folder_id,
            header_flows=header_flows,
            page=page,
            size=size,
            request_options=request_options,
        )
        return _response.data

    async def create_flow(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        icon_bg_color: typing.Optional[str] = OMIT,
        gradient: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        webhook: typing.Optional[bool] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FlowRead:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        icon : typing.Optional[str]

        icon_bg_color : typing.Optional[str]

        gradient : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        is_component : typing.Optional[bool]

        updated_at : typing.Optional[dt.datetime]

        webhook : typing.Optional[bool]
            Can be used on the webhook endpoint

        endpoint_name : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        locked : typing.Optional[bool]

        mcp_enabled : typing.Optional[bool]
            Can be exposed in the MCP server

        action_name : typing.Optional[str]
            The name of the action associated with the flow

        action_description : typing.Optional[str]
            The description of the action associated with the flow

        access_type : typing.Optional[AccessTypeEnum]

        user_id : typing.Optional[str]

        folder_id : typing.Optional[str]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.create_flow(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_flow(
            name=name,
            description=description,
            icon=icon,
            icon_bg_color=icon_bg_color,
            gradient=gradient,
            data=data,
            is_component=is_component,
            updated_at=updated_at,
            webhook=webhook,
            endpoint_name=endpoint_name,
            tags=tags,
            locked=locked,
            mcp_enabled=mcp_enabled,
            action_name=action_name,
            action_description=action_description,
            access_type=access_type,
            user_id=user_id,
            folder_id=folder_id,
            fs_path=fs_path,
            request_options=request_options,
        )
        return _response.data

    async def delete_multiple_flows(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete multiple flows by their IDs.

        Args:
            flow_ids (List[str]): The list of flow IDs to delete.
            user (User, optional): The user making the request. Defaults to the current active user.
            db (Session, optional): The database session.

        Returns:
            dict: A dictionary containing the number of flows deleted.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.delete_multiple_flows(
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_multiple_flows(request=request, request_options=request_options)
        return _response.data

    async def read_flow(self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> FlowRead:
        """
        Read a flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.read_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_flow(flow_id, request_options=request_options)
        return _response.data

    async def delete_flow(self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a flow.

        Parameters
        ----------
        flow_id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.delete_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_flow(flow_id, request_options=request_options)
        return _response.data

    async def update_flow(
        self,
        flow_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        folder_id: typing.Optional[str] = OMIT,
        endpoint_name: typing.Optional[str] = OMIT,
        mcp_enabled: typing.Optional[bool] = OMIT,
        locked: typing.Optional[bool] = OMIT,
        action_name: typing.Optional[str] = OMIT,
        action_description: typing.Optional[str] = OMIT,
        access_type: typing.Optional[AccessTypeEnum] = OMIT,
        fs_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FlowRead:
        """
        Update a flow.

        Parameters
        ----------
        flow_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        folder_id : typing.Optional[str]

        endpoint_name : typing.Optional[str]

        mcp_enabled : typing.Optional[bool]

        locked : typing.Optional[bool]

        action_name : typing.Optional[str]

        action_description : typing.Optional[str]

        access_type : typing.Optional[AccessTypeEnum]

        fs_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.update_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_flow(
            flow_id,
            name=name,
            description=description,
            data=data,
            folder_id=folder_id,
            endpoint_name=endpoint_name,
            mcp_enabled=mcp_enabled,
            locked=locked,
            action_name=action_name,
            action_description=action_description,
            access_type=access_type,
            fs_path=fs_path,
            request_options=request_options,
        )
        return _response.data

    async def read_public_flow(
        self, flow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowRead:
        """
        Read a public flow.

        Parameters
        ----------
        flow_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FlowRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.read_public_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_public_flow(flow_id, request_options=request_options)
        return _response.data

    async def create_flows(
        self, *, flows: typing.Sequence[FlowCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Create multiple new flows.

        Parameters
        ----------
        flows : typing.Sequence[FlowCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FlowCreate

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.create_flows(
                flows=[
                    FlowCreate(
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_flows(flows=flows, request_options=request_options)
        return _response.data

    async def upload_file(
        self,
        *,
        file: core.File,
        folder_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FlowRead]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        folder_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.upload_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file(file=file, folder_id=folder_id, request_options=request_options)
        return _response.data

    async def download_multiple_file(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download all flows as a zip file.

        Parameters
        ----------
        request : typing.Sequence[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.download_multiple_file(
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_multiple_file(request=request, request_options=request_options)
        return _response.data

    async def read_basic_examples(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Retrieve a list of basic example flows.

        Args:
            session (Session): The database session.

        Returns:
            list[FlowRead]: A list of basic example flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.read_basic_examples()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_basic_examples(request_options=request_options)
        return _response.data

    async def get_starter_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GraphDumpResponseOutput]:
        """
        Get a list of starter projects.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GraphDumpResponseOutput]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.flows.get_starter_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_starter_projects(request_options=request_options)
        return _response.data
