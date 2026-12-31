

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook_v2 import WebhookV2
from .raw_client import AsyncRawCoreWebhooksV2Client, RawCoreWebhooksV2Client


OMIT = typing.cast(typing.Any, ...)


class CoreWebhooksV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreWebhooksV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreWebhooksV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreWebhooksV2Client
        """
        return self._raw_client

    def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[WebhookV2]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WebhookV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks_v2.get_a_list_of_all_subscribed_webhooks_for_current_user()
        """
        _response = self._raw_client.get_a_list_of_all_subscribed_webhooks_for_current_user(
            request_options=request_options
        )
        return _response.data

    def create_a_webhook(
        self,
        *,
        subscription_type: str,
        target_url: str,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WebhookV2]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Subscription Type** | **Information** |
        | --- | --- |
        | Authentication::Events::AccessInvited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | Employees::Events::EmployeeCreated | When creating a new employee, after submitting the form, this event gets triggered. |
        | Employees::Events::EmployeeUpdated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | Employees::Events::EmployeeTerminated | When terminating an employee, after submitting the form, this event gets triggered |
        | Employees::Events::EmployeeUnterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | Attendance::Events::ClockIn | When the user clocks in and starts the timer, this event is triggered. |
        | Attendance::Events::ClockOut | When the user clocks out and stops the timer, this event is triggered |
        | Attendance::Events::AttendanceShiftCreated | When the user creates a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftUpdated | When the user edits a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftDeleted | When the user deletes a shift, this event is triggered |
        | Ats::Events::ApplicationCreated | When a candidate applies for a posting. |
        | Ats::Events::ApplicationUpdated | When a candidates application for a posting suffers changes. |
        | Ats::Events::JobPostingCreated | When a job posting is created. |
        | Ats::Events::JobPostingUpdated | When a job posting is updated. |
        | Ats::Events::JobPostingDeleted | When a job posting is deleted. |
        | Timeoff::Events::LeaveCreated | When a Timeoff Leave is created. |
        | Timeoff::Events::LeaveDestroyed | When a Timeoff Leave is destroyed. |
        | Timeoff::Events::LeaveUpdated | When a Timeoff Leave suffers any changes. |
        | Timeoff::Events::LeaveApproved | When a Timeoff Leave is explicitly approved. |
        | Timeoff::Events::LeaveRejected | When a Timeoff Leave is rejected. |
        | Documents::Events::Created | When a document is created. |
        | Tasks::Events::Created | When a task is created. |
        | Contracts::Events::ContractVersionCreated | When a contract version is created. |
        | Payroll::Events::SupplementCreated | When a payroll supplement is created. |
        | Payroll::Events::SupplementUpdated | When a payroll supplement is updated. |
        | Payroll::Events::SupplementDeleted | When a payroll supplement is deleted. |

        Parameters
        ----------
        subscription_type : str

        target_url : str

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WebhookV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks_v2.create_a_webhook(
            subscription_type="Employees::Events::EmployeeCreated",
            target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
        )
        """
        _response = self._raw_client.create_a_webhook(
            subscription_type=subscription_type,
            target_url=target_url,
            name=name,
            challenge=challenge,
            request_options=request_options,
        )
        return _response.data

    def update_a_webhook(
        self,
        id: str,
        *,
        target_url: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookV2:
        """
        Update a Webook

        Parameters
        ----------
        id : str
            (Required)

        target_url : typing.Optional[str]

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks_v2.update_a_webhook(
            id="id",
        )
        """
        _response = self._raw_client.update_a_webhook(
            id, target_url=target_url, name=name, challenge=challenge, request_options=request_options
        )
        return _response.data

    def delete_a_webhook(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WebhookV2:
        """
        Delete a Webook

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_webhooks_v2.delete_a_webhook(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_webhook(id, request_options=request_options)
        return _response.data


class AsyncCoreWebhooksV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreWebhooksV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreWebhooksV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreWebhooksV2Client
        """
        return self._raw_client

    async def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[WebhookV2]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WebhookV2]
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
            await client.core_webhooks_v2.get_a_list_of_all_subscribed_webhooks_for_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_all_subscribed_webhooks_for_current_user(
            request_options=request_options
        )
        return _response.data

    async def create_a_webhook(
        self,
        *,
        subscription_type: str,
        target_url: str,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WebhookV2]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Subscription Type** | **Information** |
        | --- | --- |
        | Authentication::Events::AccessInvited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | Employees::Events::EmployeeCreated | When creating a new employee, after submitting the form, this event gets triggered. |
        | Employees::Events::EmployeeUpdated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | Employees::Events::EmployeeTerminated | When terminating an employee, after submitting the form, this event gets triggered |
        | Employees::Events::EmployeeUnterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | Attendance::Events::ClockIn | When the user clocks in and starts the timer, this event is triggered. |
        | Attendance::Events::ClockOut | When the user clocks out and stops the timer, this event is triggered |
        | Attendance::Events::AttendanceShiftCreated | When the user creates a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftUpdated | When the user edits a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftDeleted | When the user deletes a shift, this event is triggered |
        | Ats::Events::ApplicationCreated | When a candidate applies for a posting. |
        | Ats::Events::ApplicationUpdated | When a candidates application for a posting suffers changes. |
        | Ats::Events::JobPostingCreated | When a job posting is created. |
        | Ats::Events::JobPostingUpdated | When a job posting is updated. |
        | Ats::Events::JobPostingDeleted | When a job posting is deleted. |
        | Timeoff::Events::LeaveCreated | When a Timeoff Leave is created. |
        | Timeoff::Events::LeaveDestroyed | When a Timeoff Leave is destroyed. |
        | Timeoff::Events::LeaveUpdated | When a Timeoff Leave suffers any changes. |
        | Timeoff::Events::LeaveApproved | When a Timeoff Leave is explicitly approved. |
        | Timeoff::Events::LeaveRejected | When a Timeoff Leave is rejected. |
        | Documents::Events::Created | When a document is created. |
        | Tasks::Events::Created | When a task is created. |
        | Contracts::Events::ContractVersionCreated | When a contract version is created. |
        | Payroll::Events::SupplementCreated | When a payroll supplement is created. |
        | Payroll::Events::SupplementUpdated | When a payroll supplement is updated. |
        | Payroll::Events::SupplementDeleted | When a payroll supplement is deleted. |

        Parameters
        ----------
        subscription_type : str

        target_url : str

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WebhookV2]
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
            await client.core_webhooks_v2.create_a_webhook(
                subscription_type="Employees::Events::EmployeeCreated",
                target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_webhook(
            subscription_type=subscription_type,
            target_url=target_url,
            name=name,
            challenge=challenge,
            request_options=request_options,
        )
        return _response.data

    async def update_a_webhook(
        self,
        id: str,
        *,
        target_url: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookV2:
        """
        Update a Webook

        Parameters
        ----------
        id : str
            (Required)

        target_url : typing.Optional[str]

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookV2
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
            await client.core_webhooks_v2.update_a_webhook(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_webhook(
            id, target_url=target_url, name=name, challenge=challenge, request_options=request_options
        )
        return _response.data

    async def delete_a_webhook(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WebhookV2:
        """
        Delete a Webook

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookV2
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
            await client.core_webhooks_v2.delete_a_webhook(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_webhook(id, request_options=request_options)
        return _response.data
