

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_attribute_dto import BaseAttributeDto
from ..types.function_group_code import FunctionGroupCode
from ..types.request_attribute import RequestAttribute
from .raw_client import AsyncRawConnectorAttributesClient, RawConnectorAttributesClient


OMIT = typing.cast(typing.Any, ...)


class ConnectorAttributesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConnectorAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConnectorAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConnectorAttributesClient
        """
        return self._raw_client

    def validate_attributes(
        self,
        functional_group: FunctionGroupCode,
        kind: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        functional_group : FunctionGroupCode
            Function Group

        kind : str
            Kind

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AttributeContentType,
            FernApi,
            FunctionGroupCode,
            RequestAttribute_V2,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.connector_attributes.validate_attributes(
            functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
            kind="kind",
            request=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.validate_attributes(
            functional_group, kind, request=request, request_options=request_options
        )
        return _response.data

    def list_attribute_definitions(
        self, functional_group: FunctionGroupCode, kind: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        functional_group : FunctionGroupCode
            Function Group

        kind : str
            Kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Attributes retrieved

        Examples
        --------
        from fern import FernApi, FunctionGroupCode

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.connector_attributes.list_attribute_definitions(
            functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
            kind="kind",
        )
        """
        _response = self._raw_client.list_attribute_definitions(functional_group, kind, request_options=request_options)
        return _response.data


class AsyncConnectorAttributesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConnectorAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConnectorAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConnectorAttributesClient
        """
        return self._raw_client

    async def validate_attributes(
        self,
        functional_group: FunctionGroupCode,
        kind: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        functional_group : FunctionGroupCode
            Function Group

        kind : str
            Kind

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AttributeContentType,
            FunctionGroupCode,
            RequestAttribute_V2,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.connector_attributes.validate_attributes(
                functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
                kind="kind",
                request=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_attributes(
            functional_group, kind, request=request, request_options=request_options
        )
        return _response.data

    async def list_attribute_definitions(
        self, functional_group: FunctionGroupCode, kind: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        functional_group : FunctionGroupCode
            Function Group

        kind : str
            Kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Attributes retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FunctionGroupCode

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.connector_attributes.list_attribute_definitions(
                functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
                kind="kind",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_attribute_definitions(
            functional_group, kind, request_options=request_options
        )
        return _response.data
