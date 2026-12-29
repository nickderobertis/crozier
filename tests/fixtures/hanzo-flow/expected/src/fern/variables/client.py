

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.variable_read import VariableRead
from .raw_client import AsyncRawVariablesClient, RawVariablesClient


OMIT = typing.cast(typing.Any, ...)


class VariablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVariablesClient
        """
        return self._raw_client

    def read_variables(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[VariableRead]:
        """
        Read all variables.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VariableRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.variables.read_variables()
        """
        _response = self._raw_client.read_variables(request_options=request_options)
        return _response.data

    def create_variable(
        self,
        *,
        name: str,
        value: str,
        default_fields: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VariableRead:
        """
        Create a new variable.

        Parameters
        ----------
        name : str
            Name of the variable

        value : str
            Encrypted value of the variable

        default_fields : typing.Optional[typing.Sequence[str]]

        type : typing.Optional[str]
            Type of the variable

        created_at : typing.Optional[dt.datetime]
            Creation time of the variable

        updated_at : typing.Optional[dt.datetime]
            Creation time of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VariableRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.variables.create_variable(
            name="name",
            value="value",
        )
        """
        _response = self._raw_client.create_variable(
            name=name,
            value=value,
            default_fields=default_fields,
            type=type,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_variable(self, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a variable.

        Parameters
        ----------
        variable_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.variables.delete_variable(
            variable_id="variable_id",
        )
        """
        _response = self._raw_client.delete_variable(variable_id, request_options=request_options)
        return _response.data

    def update_variable(
        self,
        variable_id: str,
        *,
        id: str,
        name: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        default_fields: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VariableRead:
        """
        Update a variable.

        Parameters
        ----------
        variable_id : str

        id : str

        name : typing.Optional[str]
            Name of the variable

        value : typing.Optional[str]
            Encrypted value of the variable

        default_fields : typing.Optional[typing.Sequence[str]]
            Default fields for the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VariableRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.variables.update_variable(
            variable_id="variable_id",
            id="id",
        )
        """
        _response = self._raw_client.update_variable(
            variable_id, id=id, name=name, value=value, default_fields=default_fields, request_options=request_options
        )
        return _response.data


class AsyncVariablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVariablesClient
        """
        return self._raw_client

    async def read_variables(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VariableRead]:
        """
        Read all variables.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VariableRead]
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
            await client.variables.read_variables()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_variables(request_options=request_options)
        return _response.data

    async def create_variable(
        self,
        *,
        name: str,
        value: str,
        default_fields: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VariableRead:
        """
        Create a new variable.

        Parameters
        ----------
        name : str
            Name of the variable

        value : str
            Encrypted value of the variable

        default_fields : typing.Optional[typing.Sequence[str]]

        type : typing.Optional[str]
            Type of the variable

        created_at : typing.Optional[dt.datetime]
            Creation time of the variable

        updated_at : typing.Optional[dt.datetime]
            Creation time of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VariableRead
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
            await client.variables.create_variable(
                name="name",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_variable(
            name=name,
            value=value,
            default_fields=default_fields,
            type=type,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_variable(
        self, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a variable.

        Parameters
        ----------
        variable_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.variables.delete_variable(
                variable_id="variable_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_variable(variable_id, request_options=request_options)
        return _response.data

    async def update_variable(
        self,
        variable_id: str,
        *,
        id: str,
        name: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        default_fields: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VariableRead:
        """
        Update a variable.

        Parameters
        ----------
        variable_id : str

        id : str

        name : typing.Optional[str]
            Name of the variable

        value : typing.Optional[str]
            Encrypted value of the variable

        default_fields : typing.Optional[typing.Sequence[str]]
            Default fields for the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VariableRead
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
            await client.variables.update_variable(
                variable_id="variable_id",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_variable(
            variable_id, id=id, name=name, value=value, default_fields=default_fields, request_options=request_options
        )
        return _response.data
