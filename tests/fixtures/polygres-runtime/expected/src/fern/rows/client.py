

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.row_context_request import RowContextRequest
from ..types.row_write_request_mode import RowWriteRequestMode
from ..types.row_write_result import RowWriteResult
from ..types.row_write_validation import RowWriteValidation
from .raw_client import AsyncRawRowsClient, RawRowsClient


OMIT = typing.cast(typing.Any, ...)


class RowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRowsClient
        """
        return self._raw_client

    def runtime_list_tables(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.rows.runtime_list_tables()
        """
        _response = self._raw_client.runtime_list_tables(request_options=request_options)
        return _response.data

    def runtime_get_table_rows(
        self,
        schema_name: str,
        table_name: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.rows.runtime_get_table_rows(
            schema_name="schema_name",
            table_name="table_name",
        )
        """
        _response = self._raw_client.runtime_get_table_rows(
            schema_name, table_name, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def runtime_write_row(
        self,
        schema_name: str,
        table_name: str,
        *,
        row: typing.Dict[str, typing.Any],
        idempotency_key: typing.Optional[str] = None,
        conflict_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        context: typing.Optional[RowContextRequest] = OMIT,
        mode: typing.Optional[RowWriteRequestMode] = OMIT,
        returning: typing.Optional[typing.Sequence[str]] = OMIT,
        update_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RowWriteResult:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        row : typing.Dict[str, typing.Any]

        idempotency_key : typing.Optional[str]

        conflict_columns : typing.Optional[typing.Sequence[str]]

        context : typing.Optional[RowContextRequest]

        mode : typing.Optional[RowWriteRequestMode]

        returning : typing.Optional[typing.Sequence[str]]

        update_columns : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RowWriteResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.rows.runtime_write_row(
            schema_name="schema_name",
            table_name="table_name",
            row={"key": "value"},
        )
        """
        _response = self._raw_client.runtime_write_row(
            schema_name,
            table_name,
            row=row,
            idempotency_key=idempotency_key,
            conflict_columns=conflict_columns,
            context=context,
            mode=mode,
            returning=returning,
            update_columns=update_columns,
            request_options=request_options,
        )
        return _response.data

    def runtime_validate_row_write(
        self,
        schema_name: str,
        table_name: str,
        *,
        row: typing.Dict[str, typing.Any],
        idempotency_key: typing.Optional[str] = None,
        conflict_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        context: typing.Optional[RowContextRequest] = OMIT,
        mode: typing.Optional[RowWriteRequestMode] = OMIT,
        returning: typing.Optional[typing.Sequence[str]] = OMIT,
        update_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RowWriteValidation:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        row : typing.Dict[str, typing.Any]

        idempotency_key : typing.Optional[str]

        conflict_columns : typing.Optional[typing.Sequence[str]]

        context : typing.Optional[RowContextRequest]

        mode : typing.Optional[RowWriteRequestMode]

        returning : typing.Optional[typing.Sequence[str]]

        update_columns : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RowWriteValidation
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.rows.runtime_validate_row_write(
            schema_name="schema_name",
            table_name="table_name",
            row={"key": "value"},
        )
        """
        _response = self._raw_client.runtime_validate_row_write(
            schema_name,
            table_name,
            row=row,
            idempotency_key=idempotency_key,
            conflict_columns=conflict_columns,
            context=context,
            mode=mode,
            returning=returning,
            update_columns=update_columns,
            request_options=request_options,
        )
        return _response.data


class AsyncRowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRowsClient
        """
        return self._raw_client

    async def runtime_list_tables(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.rows.runtime_list_tables()


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_list_tables(request_options=request_options)
        return _response.data

    async def runtime_get_table_rows(
        self,
        schema_name: str,
        table_name: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        limit : typing.Optional[int]

        cursor : typing.Optional[str]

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.rows.runtime_get_table_rows(
                schema_name="schema_name",
                table_name="table_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_get_table_rows(
            schema_name, table_name, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def runtime_write_row(
        self,
        schema_name: str,
        table_name: str,
        *,
        row: typing.Dict[str, typing.Any],
        idempotency_key: typing.Optional[str] = None,
        conflict_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        context: typing.Optional[RowContextRequest] = OMIT,
        mode: typing.Optional[RowWriteRequestMode] = OMIT,
        returning: typing.Optional[typing.Sequence[str]] = OMIT,
        update_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RowWriteResult:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        row : typing.Dict[str, typing.Any]

        idempotency_key : typing.Optional[str]

        conflict_columns : typing.Optional[typing.Sequence[str]]

        context : typing.Optional[RowContextRequest]

        mode : typing.Optional[RowWriteRequestMode]

        returning : typing.Optional[typing.Sequence[str]]

        update_columns : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RowWriteResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.rows.runtime_write_row(
                schema_name="schema_name",
                table_name="table_name",
                row={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_write_row(
            schema_name,
            table_name,
            row=row,
            idempotency_key=idempotency_key,
            conflict_columns=conflict_columns,
            context=context,
            mode=mode,
            returning=returning,
            update_columns=update_columns,
            request_options=request_options,
        )
        return _response.data

    async def runtime_validate_row_write(
        self,
        schema_name: str,
        table_name: str,
        *,
        row: typing.Dict[str, typing.Any],
        idempotency_key: typing.Optional[str] = None,
        conflict_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        context: typing.Optional[RowContextRequest] = OMIT,
        mode: typing.Optional[RowWriteRequestMode] = OMIT,
        returning: typing.Optional[typing.Sequence[str]] = OMIT,
        update_columns: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RowWriteValidation:
        """
        Parameters
        ----------
        schema_name : str

        table_name : str

        row : typing.Dict[str, typing.Any]

        idempotency_key : typing.Optional[str]

        conflict_columns : typing.Optional[typing.Sequence[str]]

        context : typing.Optional[RowContextRequest]

        mode : typing.Optional[RowWriteRequestMode]

        returning : typing.Optional[typing.Sequence[str]]

        update_columns : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RowWriteValidation
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.rows.runtime_validate_row_write(
                schema_name="schema_name",
                table_name="table_name",
                row={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_validate_row_write(
            schema_name,
            table_name,
            row=row,
            idempotency_key=idempotency_key,
            conflict_columns=conflict_columns,
            context=context,
            mode=mode,
            returning=returning,
            update_columns=update_columns,
            request_options=request_options,
        )
        return _response.data
