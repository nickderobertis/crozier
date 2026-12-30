

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alert import Alert
from .raw_client import AsyncRawTemplateClient, RawTemplateClient
from .types.post_templates_request_conditions_item import PostTemplatesRequestConditionsItem


OMIT = typing.cast(typing.Any, ...)


class TemplateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTemplateClient
        """
        return self._raw_client

    def create_template(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostTemplatesRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Creates a new template.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostTemplatesRequestConditionsItem]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the newly created template.

        Examples
        --------
        from fern.template import PostTemplatesRequestConditionsItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.template.create_template(
            user_id="me",
            alert_system="barchart.com",
            conditions=[PostTemplatesRequestConditionsItem()],
        )
        """
        _response = self._raw_client.create_template(
            user_id=user_id,
            alert_system=alert_system,
            conditions=conditions,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncTemplateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTemplateClient
        """
        return self._raw_client

    async def create_template(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostTemplatesRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Creates a new template.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostTemplatesRequestConditionsItem]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the newly created template.

        Examples
        --------
        import asyncio

        from fern.template import PostTemplatesRequestConditionsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.template.create_template(
                user_id="me",
                alert_system="barchart.com",
                conditions=[PostTemplatesRequestConditionsItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_template(
            user_id=user_id,
            alert_system=alert_system,
            conditions=conditions,
            name=name,
            request_options=request_options,
        )
        return _response.data
