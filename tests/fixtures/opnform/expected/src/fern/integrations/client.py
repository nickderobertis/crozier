

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.form_integration import FormIntegration
from ..types.integration_event import IntegrationEvent
from .raw_client import AsyncRawIntegrationsClient, RawIntegrationsClient
from .types.delete_open_forms_form_integrations_integrationid_response import (
    DeleteOpenFormsFormIntegrationsIntegrationidResponse,
)
from .types.post_open_forms_form_integrations_request_data import PostOpenFormsFormIntegrationsRequestData
from .types.post_open_forms_form_integrations_request_integration_id import (
    PostOpenFormsFormIntegrationsRequestIntegrationId,
)
from .types.post_open_forms_form_integrations_request_status import PostOpenFormsFormIntegrationsRequestStatus
from .types.post_open_forms_form_integrations_response import PostOpenFormsFormIntegrationsResponse
from .types.put_open_forms_form_integrations_integrationid_request_data import (
    PutOpenFormsFormIntegrationsIntegrationidRequestData,
)
from .types.put_open_forms_form_integrations_integrationid_request_integration_id import (
    PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
)
from .types.put_open_forms_form_integrations_integrationid_request_status import (
    PutOpenFormsFormIntegrationsIntegrationidRequestStatus,
)
from .types.put_open_forms_form_integrations_integrationid_response import (
    PutOpenFormsFormIntegrationsIntegrationidResponse,
)


OMIT = typing.cast(typing.Any, ...)


class IntegrationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIntegrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIntegrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIntegrationsClient
        """
        return self._raw_client

    def list_form_integrations(
        self, form: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FormIntegration]:
        """
        List all integrations configured for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FormIntegration]
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.list_form_integrations(
            form=1.1,
        )
        """
        _response = self._raw_client.list_form_integrations(form, request_options=request_options)
        return _response.data

    def create_webhook_integration(
        self,
        form: float,
        *,
        integration_id: PostOpenFormsFormIntegrationsRequestIntegrationId,
        data: PostOpenFormsFormIntegrationsRequestData,
        status: typing.Optional[PostOpenFormsFormIntegrationsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOpenFormsFormIntegrationsResponse:
        """
        Create a new generic webhook or provider-specific Make integration for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integration_id : PostOpenFormsFormIntegrationsRequestIntegrationId
            Use "webhook" for a generic webhook or "make" for the official OpnForm app on Make

        data : PostOpenFormsFormIntegrationsRequestData

        status : typing.Optional[PostOpenFormsFormIntegrationsRequestStatus]
            The initial status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenFormsFormIntegrationsResponse
            Webhook created successfully

        Examples
        --------
        from fern.integrations import (
            PostOpenFormsFormIntegrationsRequestData,
            PostOpenFormsFormIntegrationsRequestIntegrationId,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.create_webhook_integration(
            form=1.1,
            integration_id=PostOpenFormsFormIntegrationsRequestIntegrationId.WEBHOOK,
            data=PostOpenFormsFormIntegrationsRequestData(
                webhook_url="webhook_url",
            ),
        )
        """
        _response = self._raw_client.create_webhook_integration(
            form, integration_id=integration_id, data=data, status=status, request_options=request_options
        )
        return _response.data

    def update_webhook_integration(
        self,
        form: float,
        integrationid: float,
        *,
        integration_id: PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        data: PutOpenFormsFormIntegrationsIntegrationidRequestData,
        status: typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutOpenFormsFormIntegrationsIntegrationidResponse:
        """
        Update an existing webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        integration_id : PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId
            Must be "webhook"

        data : PutOpenFormsFormIntegrationsIntegrationidRequestData

        status : typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus]
            The status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutOpenFormsFormIntegrationsIntegrationidResponse
            Webhook updated successfully

        Examples
        --------
        from fern.integrations import (
            PutOpenFormsFormIntegrationsIntegrationidRequestData,
            PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.update_webhook_integration(
            form=1.1,
            integrationid=1.1,
            integration_id=PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId.WEBHOOK,
            data=PutOpenFormsFormIntegrationsIntegrationidRequestData(
                webhook_url="webhook_url",
            ),
        )
        """
        _response = self._raw_client.update_webhook_integration(
            form,
            integrationid,
            integration_id=integration_id,
            data=data,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def delete_webhook_integration(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenFormsFormIntegrationsIntegrationidResponse:
        """
        Delete a webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenFormsFormIntegrationsIntegrationidResponse
            Webhook deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.delete_webhook_integration(
            form=1.1,
            integrationid=1.1,
        )
        """
        _response = self._raw_client.delete_webhook_integration(form, integrationid, request_options=request_options)
        return _response.data

    def list_webhook_events(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IntegrationEvent]:
        """
        List past webhook dispatch events for an integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IntegrationEvent]
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.integrations.list_webhook_events(
            form=1.1,
            integrationid=1.1,
        )
        """
        _response = self._raw_client.list_webhook_events(form, integrationid, request_options=request_options)
        return _response.data


class AsyncIntegrationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIntegrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIntegrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIntegrationsClient
        """
        return self._raw_client

    async def list_form_integrations(
        self, form: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FormIntegration]:
        """
        List all integrations configured for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FormIntegration]
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.list_form_integrations(
                form=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_form_integrations(form, request_options=request_options)
        return _response.data

    async def create_webhook_integration(
        self,
        form: float,
        *,
        integration_id: PostOpenFormsFormIntegrationsRequestIntegrationId,
        data: PostOpenFormsFormIntegrationsRequestData,
        status: typing.Optional[PostOpenFormsFormIntegrationsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostOpenFormsFormIntegrationsResponse:
        """
        Create a new generic webhook or provider-specific Make integration for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integration_id : PostOpenFormsFormIntegrationsRequestIntegrationId
            Use "webhook" for a generic webhook or "make" for the official OpnForm app on Make

        data : PostOpenFormsFormIntegrationsRequestData

        status : typing.Optional[PostOpenFormsFormIntegrationsRequestStatus]
            The initial status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenFormsFormIntegrationsResponse
            Webhook created successfully

        Examples
        --------
        import asyncio

        from fern.integrations import (
            PostOpenFormsFormIntegrationsRequestData,
            PostOpenFormsFormIntegrationsRequestIntegrationId,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.create_webhook_integration(
                form=1.1,
                integration_id=PostOpenFormsFormIntegrationsRequestIntegrationId.WEBHOOK,
                data=PostOpenFormsFormIntegrationsRequestData(
                    webhook_url="webhook_url",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook_integration(
            form, integration_id=integration_id, data=data, status=status, request_options=request_options
        )
        return _response.data

    async def update_webhook_integration(
        self,
        form: float,
        integrationid: float,
        *,
        integration_id: PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        data: PutOpenFormsFormIntegrationsIntegrationidRequestData,
        status: typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutOpenFormsFormIntegrationsIntegrationidResponse:
        """
        Update an existing webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        integration_id : PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId
            Must be "webhook"

        data : PutOpenFormsFormIntegrationsIntegrationidRequestData

        status : typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus]
            The status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutOpenFormsFormIntegrationsIntegrationidResponse
            Webhook updated successfully

        Examples
        --------
        import asyncio

        from fern.integrations import (
            PutOpenFormsFormIntegrationsIntegrationidRequestData,
            PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.update_webhook_integration(
                form=1.1,
                integrationid=1.1,
                integration_id=PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId.WEBHOOK,
                data=PutOpenFormsFormIntegrationsIntegrationidRequestData(
                    webhook_url="webhook_url",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook_integration(
            form,
            integrationid,
            integration_id=integration_id,
            data=data,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def delete_webhook_integration(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenFormsFormIntegrationsIntegrationidResponse:
        """
        Delete a webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenFormsFormIntegrationsIntegrationidResponse
            Webhook deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.delete_webhook_integration(
                form=1.1,
                integrationid=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook_integration(
            form, integrationid, request_options=request_options
        )
        return _response.data

    async def list_webhook_events(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IntegrationEvent]:
        """
        List past webhook dispatch events for an integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IntegrationEvent]
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.integrations.list_webhook_events(
                form=1.1,
                integrationid=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_webhook_events(form, integrationid, request_options=request_options)
        return _response.data
