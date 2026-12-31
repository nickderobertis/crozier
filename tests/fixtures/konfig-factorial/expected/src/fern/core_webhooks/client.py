

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook import Webhook
from .raw_client import AsyncRawCoreWebhooksClient, RawCoreWebhooksClient


OMIT = typing.cast(typing.Any, ...)


class CoreWebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreWebhooksClient
        """
        return self._raw_client

    def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks.get_a_list_of_all_subscribed_webhooks_for_current_user()
        """
        _response = self._raw_client.get_a_list_of_all_subscribed_webhooks_for_current_user(
            request_options=request_options
        )
        return _response.data

    def create_a_webhook(
        self, *, type: str, target_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Type** | **Information** |
        | --- | --- |
        | employee_invited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | employee_created | When creating a new employee, after submitting the form, this event gets triggered. |
        | employee_updated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | employee_terminated | When terminating an employee, after submitting the form, this event gets triggered |
        | employee_unterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | attendance_clockin | When the user clocks in and starts the timer, this event is triggered. |
        | attendance_clockout | When the user clocks out and stops the timer, this event is triggered |
        | attendance_shift_created | When the user creates a shift, this event is triggered |
        | attendance_shift_updated | When the user edits a shift, this event is triggered |
        | attendance_shift_deleted | When the user deletes a shift, this event is triggered |
        | ats_application_created | When a candidate applies for a posting. |
        | ats_application_updated | When a candidates application for a posting suffers changes. |
        | ats_job_posting_created | When a job posting is created. |
        | ats_job_posting_updated | When a job posting is updated. |
        | ats_job_posting_deleted | When a job posting is deleted. |
        | timeoff_leave_created | When a Timeoff Leave is created. |
        | timeoff_leave_destroyed | When a Timeoff Leave is destroyed. |
        | timeoff_leave_updated | When a Timeoff Leave suffers any changes. |
        | timeoff_leave_approved | When a Timeoff Leave is explicitly approved. |
        | timeoff_leave_rejected | When a Timeoff Leave is rejected. |
        | shift_management_shift_destroyed | When a single Shift Management Shift is destroyed. |
        | shift_management_shift_bulk_destroyed | When Shift Management Shifts are destroyed in bulk. |
        | document_created | When a document is created. |
        | task_created | When a task is created. |
        | contract_version_created | When a contract version is created. |

        Parameters
        ----------
        type : str

        target_url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks.create_a_webhook(
            type="employee_created",
            target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
        )
        """
        _response = self._raw_client.create_a_webhook(type=type, target_url=target_url, request_options=request_options)
        return _response.data

    def delete_a_webhook(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Delete a Webhook

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks.delete_a_webhook(
            id=1,
        )
        """
        _response = self._raw_client.delete_a_webhook(id, request_options=request_options)
        return _response.data


class AsyncCoreWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreWebhooksClient
        """
        return self._raw_client

    async def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_webhooks.get_a_list_of_all_subscribed_webhooks_for_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_all_subscribed_webhooks_for_current_user(
            request_options=request_options
        )
        return _response.data

    async def create_a_webhook(
        self, *, type: str, target_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Type** | **Information** |
        | --- | --- |
        | employee_invited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | employee_created | When creating a new employee, after submitting the form, this event gets triggered. |
        | employee_updated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | employee_terminated | When terminating an employee, after submitting the form, this event gets triggered |
        | employee_unterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | attendance_clockin | When the user clocks in and starts the timer, this event is triggered. |
        | attendance_clockout | When the user clocks out and stops the timer, this event is triggered |
        | attendance_shift_created | When the user creates a shift, this event is triggered |
        | attendance_shift_updated | When the user edits a shift, this event is triggered |
        | attendance_shift_deleted | When the user deletes a shift, this event is triggered |
        | ats_application_created | When a candidate applies for a posting. |
        | ats_application_updated | When a candidates application for a posting suffers changes. |
        | ats_job_posting_created | When a job posting is created. |
        | ats_job_posting_updated | When a job posting is updated. |
        | ats_job_posting_deleted | When a job posting is deleted. |
        | timeoff_leave_created | When a Timeoff Leave is created. |
        | timeoff_leave_destroyed | When a Timeoff Leave is destroyed. |
        | timeoff_leave_updated | When a Timeoff Leave suffers any changes. |
        | timeoff_leave_approved | When a Timeoff Leave is explicitly approved. |
        | timeoff_leave_rejected | When a Timeoff Leave is rejected. |
        | shift_management_shift_destroyed | When a single Shift Management Shift is destroyed. |
        | shift_management_shift_bulk_destroyed | When Shift Management Shifts are destroyed in bulk. |
        | document_created | When a document is created. |
        | task_created | When a task is created. |
        | contract_version_created | When a contract version is created. |

        Parameters
        ----------
        type : str

        target_url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_webhooks.create_a_webhook(
                type="employee_created",
                target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_webhook(
            type=type, target_url=target_url, request_options=request_options
        )
        return _response.data

    async def delete_a_webhook(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Webhook]:
        """
        Delete a Webhook

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Webhook]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_webhooks.delete_a_webhook(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_webhook(id, request_options=request_options)
        return _response.data
