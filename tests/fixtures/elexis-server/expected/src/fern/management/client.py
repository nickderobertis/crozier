

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.config_trace_entry import ConfigTraceEntry
from .raw_client import AsyncRawManagementClient, RawManagementClient


OMIT = typing.cast(typing.Any, ...)


class ManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementClient
        """
        return self._raw_client

    def get_contact_configuration_entries(
        self, contactid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.get_contact_configuration_entries(
            contactid="contactid",
        )
        """
        _response = self._raw_client.get_contact_configuration_entries(contactid, request_options=request_options)
        return _response.data

    def set_contact_configuration(
        self, contactid: str, *, request: typing.Dict[str, str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : str

        request : typing.Dict[str, str]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.set_contact_configuration(
            contactid="contactid",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_contact_configuration(
            contactid, request=request, request_options=request_options
        )
        return _response.data

    def get_global_configuration(
        self, *, format: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        format : typing.Optional[str]
            The format of the response, json (key, values) or json-tree (defaults to json)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.get_global_configuration()
        """
        _response = self._raw_client.get_global_configuration(format=format, request_options=request_options)
        return _response.data

    def update_global_config_by_json(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.update_global_config_by_json(
            request="string",
        )
        """
        _response = self._raw_client.update_global_config_by_json(request=request, request_options=request_options)
        return _response.data

    def get_user_contact_configuration_as_tree(
        self,
        *,
        user_contact_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        user_contact_id : typing.Optional[str]
            The id of a users associated-contact

        user_id : typing.Optional[str]
            The id of a user (its associated contact will be used). Setting this will override `user-contact-id`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.get_user_contact_configuration_as_tree()
        """
        _response = self._raw_client.get_user_contact_configuration_as_tree(
            user_contact_id=user_contact_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    def get_config_trace_entry(
        self,
        *,
        contactid: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfigTraceEntry:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : typing.Optional[str]
            The contact-id to query the user config entry for

        key : typing.Optional[str]
            The config entry key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigTraceEntry
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management.get_config_trace_entry()
        """
        _response = self._raw_client.get_config_trace_entry(
            contactid=contactid, key=key, request_options=request_options
        )
        return _response.data


class AsyncManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementClient
        """
        return self._raw_client

    async def get_contact_configuration_entries(
        self, contactid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.get_contact_configuration_entries(
                contactid="contactid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_contact_configuration_entries(contactid, request_options=request_options)
        return _response.data

    async def set_contact_configuration(
        self, contactid: str, *, request: typing.Dict[str, str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : str

        request : typing.Dict[str, str]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.set_contact_configuration(
                contactid="contactid",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_contact_configuration(
            contactid, request=request, request_options=request_options
        )
        return _response.data

    async def get_global_configuration(
        self, *, format: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        format : typing.Optional[str]
            The format of the response, json (key, values) or json-tree (defaults to json)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.get_global_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_global_configuration(format=format, request_options=request_options)
        return _response.data

    async def update_global_config_by_json(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.update_global_config_by_json(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_global_config_by_json(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_user_contact_configuration_as_tree(
        self,
        *,
        user_contact_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        user_contact_id : typing.Optional[str]
            The id of a users associated-contact

        user_id : typing.Optional[str]
            The id of a user (its associated contact will be used). Setting this will override `user-contact-id`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.get_user_contact_configuration_as_tree()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_contact_configuration_as_tree(
            user_contact_id=user_contact_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def get_config_trace_entry(
        self,
        *,
        contactid: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfigTraceEntry:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        contactid : typing.Optional[str]
            The contact-id to query the user config entry for

        key : typing.Optional[str]
            The config entry key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigTraceEntry
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management.get_config_trace_entry()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_trace_entry(
            contactid=contactid, key=key, request_options=request_options
        )
        return _response.data
