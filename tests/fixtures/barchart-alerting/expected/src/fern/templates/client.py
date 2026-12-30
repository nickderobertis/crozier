

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.template import Template
from .raw_client import AsyncRawTemplatesClient, RawTemplatesClient


class TemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTemplatesClient
        """
        return self._raw_client

    def retrieve_templates_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Template]:
        """
        Retrieves all templates for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Template]
            A JSON document, containing an array of template objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.templates.retrieve_templates_for_user(
            alert_system="alert_system",
            user_id="user_id",
        )
        """
        _response = self._raw_client.retrieve_templates_for_user(alert_system, user_id, request_options=request_options)
        return _response.data

    def delete_template(self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Template:
        """
        Deletes an existing template, stopping it, if necessary.

        Parameters
        ----------
        template_id : str
            The UUID for the template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            A JSON document, conforming to the alert schema, representing the deleted template.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.templates.delete_template(
            template_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
        )
        """
        _response = self._raw_client.delete_template(template_id, request_options=request_options)
        return _response.data


class AsyncTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTemplatesClient
        """
        return self._raw_client

    async def retrieve_templates_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Template]:
        """
        Retrieves all templates for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Template]
            A JSON document, containing an array of template objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.retrieve_templates_for_user(
                alert_system="alert_system",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_templates_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data

    async def delete_template(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Template:
        """
        Deletes an existing template, stopping it, if necessary.

        Parameters
        ----------
        template_id : str
            The UUID for the template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            A JSON document, conforming to the alert schema, representing the deleted template.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.templates.delete_template(
                template_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_template(template_id, request_options=request_options)
        return _response.data
