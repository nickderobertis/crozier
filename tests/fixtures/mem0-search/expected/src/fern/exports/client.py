

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.exports_list_request_filters import ExportsListRequestFilters
from .raw_client import AsyncRawExportsClient, RawExportsClient
from .types.exports_create_request_filters import ExportsCreateRequestFilters
from .types.exports_create_response import ExportsCreateResponse


OMIT = typing.cast(typing.Any, ...)


class ExportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExportsClient
        """
        return self._raw_client

    def create(
        self,
        *,
        schema: typing.Dict[str, typing.Any],
        filters: typing.Optional[ExportsCreateRequestFilters] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportsCreateResponse:
        """
        Create a structured export of memories based on a provided schema.

        Parameters
        ----------
        schema : typing.Dict[str, typing.Any]
            Schema definition for the export

        filters : typing.Optional[ExportsCreateRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportsCreateResponse
            Export created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.exports.create(
            schema={"key": "value"},
        )
        """
        _response = self._raw_client.create(
            schema=schema, filters=filters, org_id=org_id, project_id=project_id, request_options=request_options
        )
        return _response.data

    def list(
        self,
        *,
        filters: typing.Optional[ExportsListRequestFilters] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Get the latest memory export.

        Parameters
        ----------
        filters : typing.Optional[ExportsListRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful export

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.exports.list()
        """
        _response = self._raw_client.list(
            filters=filters, org_id=org_id, project_id=project_id, request_options=request_options
        )
        return _response.data


class AsyncExportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExportsClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        schema: typing.Dict[str, typing.Any],
        filters: typing.Optional[ExportsCreateRequestFilters] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportsCreateResponse:
        """
        Create a structured export of memories based on a provided schema.

        Parameters
        ----------
        schema : typing.Dict[str, typing.Any]
            Schema definition for the export

        filters : typing.Optional[ExportsCreateRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportsCreateResponse
            Export created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.exports.create(
                schema={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            schema=schema, filters=filters, org_id=org_id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def list(
        self,
        *,
        filters: typing.Optional[ExportsListRequestFilters] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Get the latest memory export.

        Parameters
        ----------
        filters : typing.Optional[ExportsListRequestFilters]
            Filters to apply while exporting memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at.

        org_id : typing.Optional[str]
            Filter exports by organization ID

        project_id : typing.Optional[str]
            Filter exports by project ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful export

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.exports.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            filters=filters, org_id=org_id, project_id=project_id, request_options=request_options
        )
        return _response.data
