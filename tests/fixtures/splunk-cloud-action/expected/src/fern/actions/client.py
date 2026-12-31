

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action import Action
from ..types.action_mutable import ActionMutable
from ..types.action_result import ActionResult
from ..types.action_result_email_detail import ActionResultEmailDetail
from ..types.raw_json_payload import RawJsonPayload
from ..types.trigger_event_kind import TriggerEventKind
from .raw_client import AsyncRawActionsClient, RawActionsClient
from .types.trigger_event_action_metadata import TriggerEventActionMetadata


OMIT = typing.cast(typing.Any, ...)


class ActionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActionsClient
        """
        return self._raw_client

    def list_actions(
        self, tenant: str, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Action]:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Action]
            The action templates were returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.list_actions(
            tenant="wingdings-widgets",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.list_actions(tenant, authorization=authorization, request_options=request_options)
        return _response.data

    def create_action(
        self,
        tenant: str,
        *,
        authorization: str,
        request: Action,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request : Action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action template was created successfully.

        Examples
        --------
        from fern import Action_Email, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.create_action(
            tenant="wingdings-widgets",
            authorization="Authorization",
            request=Action_Email(
                name="name",
            ),
        )
        """
        _response = self._raw_client.create_action(
            tenant, authorization=authorization, request=request, request_options=request_options
        )
        return _response.data

    def get_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action template was returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.get_action(
            tenant="wingdings-widgets",
            action_name="action_name",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_action(
            tenant, action_name, authorization=authorization, request_options=request_options
        )
        return _response.data

    def trigger_action(
        self,
        tenant_path_param: str,
        action_name: str,
        *,
        authorization: str,
        action_metadata: typing.Optional[TriggerEventActionMetadata] = OMIT,
        kind: typing.Optional[TriggerEventKind] = OMIT,
        payload: typing.Optional[RawJsonPayload] = OMIT,
        trigger_condition: typing.Optional[str] = OMIT,
        trigger_name: typing.Optional[str] = OMIT,
        ttl_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tenant_path_param : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        action_metadata : typing.Optional[TriggerEventActionMetadata]

        kind : typing.Optional[TriggerEventKind]

        payload : typing.Optional[RawJsonPayload]

        trigger_condition : typing.Optional[str]
            A description of the condition that caused the trigger event.

        trigger_name : typing.Optional[str]
            The name of the trigger for which this event was created.

        ttl_seconds : typing.Optional[int]
            A time to live (TTL), expressed as seconds after createdAt, after which the trigger event will no longer be acted upon.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.trigger_action(
            tenant_path_param="wingdings-widgets",
            action_name="action_name",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.trigger_action(
            tenant_path_param,
            action_name,
            authorization=authorization,
            action_metadata=action_metadata,
            kind=kind,
            payload=payload,
            trigger_condition=trigger_condition,
            trigger_name=trigger_name,
            ttl_seconds=ttl_seconds,
            request_options=request_options,
        )
        return _response.data

    def delete_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.delete_action(
            tenant="wingdings-widgets",
            action_name="action_name",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.delete_action(
            tenant, action_name, authorization=authorization, request_options=request_options
        )
        return _response.data

    def update_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request: ActionMutable,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request : ActionMutable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action was updated successfully.

        Examples
        --------
        from fern import EmailActionMutable, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.update_action(
            tenant="wingdings-widgets",
            action_name="action_name",
            authorization="Authorization",
            request=EmailActionMutable(),
        )
        """
        _response = self._raw_client.update_action(
            tenant, action_name, authorization=authorization, request=request, request_options=request_options
        )
        return _response.data

    def get_action_status(
        self,
        tenant: str,
        action_name: str,
        status_id: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResult:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        status_id : str
            The ID of the action status.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResult
            The status was returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.get_action_status(
            tenant="wingdings-widgets",
            action_name="action_name",
            status_id="status_id",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_action_status(
            tenant, action_name, status_id, authorization=authorization, request_options=request_options
        )
        return _response.data

    def get_action_status_details(
        self,
        tenant: str,
        action_name: str,
        status_id: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ActionResultEmailDetail]:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        status_id : str
            The ID of the action status.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActionResultEmailDetail]
            The status was returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.actions.get_action_status_details(
            tenant="wingdings-widgets",
            action_name="action_name",
            status_id="status_id",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_action_status_details(
            tenant, action_name, status_id, authorization=authorization, request_options=request_options
        )
        return _response.data


class AsyncActionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActionsClient
        """
        return self._raw_client

    async def list_actions(
        self, tenant: str, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Action]:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Action]
            The action templates were returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.list_actions(
                tenant="wingdings-widgets",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_actions(
            tenant, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def create_action(
        self,
        tenant: str,
        *,
        authorization: str,
        request: Action,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request : Action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action template was created successfully.

        Examples
        --------
        import asyncio

        from fern import Action_Email, AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.create_action(
                tenant="wingdings-widgets",
                authorization="Authorization",
                request=Action_Email(
                    name="name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_action(
            tenant, authorization=authorization, request=request, request_options=request_options
        )
        return _response.data

    async def get_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action template was returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.get_action(
                tenant="wingdings-widgets",
                action_name="action_name",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action(
            tenant, action_name, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def trigger_action(
        self,
        tenant_path_param: str,
        action_name: str,
        *,
        authorization: str,
        action_metadata: typing.Optional[TriggerEventActionMetadata] = OMIT,
        kind: typing.Optional[TriggerEventKind] = OMIT,
        payload: typing.Optional[RawJsonPayload] = OMIT,
        trigger_condition: typing.Optional[str] = OMIT,
        trigger_name: typing.Optional[str] = OMIT,
        ttl_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tenant_path_param : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        action_metadata : typing.Optional[TriggerEventActionMetadata]

        kind : typing.Optional[TriggerEventKind]

        payload : typing.Optional[RawJsonPayload]

        trigger_condition : typing.Optional[str]
            A description of the condition that caused the trigger event.

        trigger_name : typing.Optional[str]
            The name of the trigger for which this event was created.

        ttl_seconds : typing.Optional[int]
            A time to live (TTL), expressed as seconds after createdAt, after which the trigger event will no longer be acted upon.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.trigger_action(
                tenant_path_param="wingdings-widgets",
                action_name="action_name",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_action(
            tenant_path_param,
            action_name,
            authorization=authorization,
            action_metadata=action_metadata,
            kind=kind,
            payload=payload,
            trigger_condition=trigger_condition,
            trigger_name=trigger_name,
            ttl_seconds=ttl_seconds,
            request_options=request_options,
        )
        return _response.data

    async def delete_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.delete_action(
                tenant="wingdings-widgets",
                action_name="action_name",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_action(
            tenant, action_name, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def update_action(
        self,
        tenant: str,
        action_name: str,
        *,
        authorization: str,
        request: ActionMutable,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Action:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request : ActionMutable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Action
            The action was updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, EmailActionMutable

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.update_action(
                tenant="wingdings-widgets",
                action_name="action_name",
                authorization="Authorization",
                request=EmailActionMutable(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_action(
            tenant, action_name, authorization=authorization, request=request, request_options=request_options
        )
        return _response.data

    async def get_action_status(
        self,
        tenant: str,
        action_name: str,
        status_id: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActionResult:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        status_id : str
            The ID of the action status.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResult
            The status was returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.get_action_status(
                tenant="wingdings-widgets",
                action_name="action_name",
                status_id="status_id",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action_status(
            tenant, action_name, status_id, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def get_action_status_details(
        self,
        tenant: str,
        action_name: str,
        status_id: str,
        *,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ActionResultEmailDetail]:
        """
        Parameters
        ----------
        tenant : str
            The tenant name.

        action_name : str
            The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.

        status_id : str
            The ID of the action status.

        authorization : str
            The access token, which is obtained from a known identity provider.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ActionResultEmailDetail]
            The status was returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.actions.get_action_status_details(
                tenant="wingdings-widgets",
                action_name="action_name",
                status_id="status_id",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_action_status_details(
            tenant, action_name, status_id, authorization=authorization, request_options=request_options
        )
        return _response.data
