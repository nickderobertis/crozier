

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dispute import Dispute
from ..types.dispute_search import DisputeSearch
from ..types.patch_request import PatchRequest
from ..types.subsequent_action import SubsequentAction
from .raw_client import AsyncRawDisputesClient, RawDisputesClient


OMIT = typing.cast(typing.Any, ...)


class DisputesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDisputesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDisputesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDisputesClient
        """
        return self._raw_client

    def list(
        self,
        *,
        start_time: typing.Optional[str] = None,
        disputed_transaction_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        next_page_token: typing.Optional[str] = None,
        dispute_state: typing.Optional[str] = None,
        update_time_before: typing.Optional[str] = None,
        update_time_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DisputeSearch:
        """
        Lists disputes with a summary set of details, which shows the <code>dispute_id</code>, <code>reason</code>, <code>status</code>, <code>dispute_state</code>, <code>dispute_life_cycle_stage</code>, <code>dispute_channel</code>, <code>dispute_amount</code>, <code>create_time</code> and <code>update_time</code> fields.<br/><br/>To filter the disputes in the response, specify one or more optional query parameters. To limit the number of disputes in the response, specify the <code>page_size</code> query parameter.<br/><br/>To list multiple disputes, set these query parameters in the request:<ul><li><code>page_size=2</code></li><li><code>start_time</code> instead of <code>disputed_transaction_id</code></li></ul><br/>If the response contains more than two disputes, it lists two disputes and includes a HATEOAS link to the next page of results.

        Parameters
        ----------
        start_time : typing.Optional[str]
            Filters the disputes in the response by a creation date and time. The start time must be within the last 180 days. Value is in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.<br/><br/>You can specify either but not both the `start_time` and `disputed_transaction_id` query parameters.

        disputed_transaction_id : typing.Optional[str]
            Filters the disputes in the response by a transaction, by ID.<br/><br/>You can specify either but not both the `start_time` and `disputed_transaction_id` query parameter.

        page_size : typing.Optional[int]
            Limits the number of disputes in the response to this value.

        next_page_token : typing.Optional[str]
            The token that describes the next page of results to fetch. The <a href="/docs/api/customer-disputes/v1/#disputes_list">list disputes</a> call returns this token in the HATEOAS links in the response.

        dispute_state : typing.Optional[str]
            Filters the disputes in the response by a state. Separate multiple values with a comma (`,`). When you specify more than one dispute_state, the response lists disputes that belong to any of the specified dispute_state.

        update_time_before : typing.Optional[str]
            The date and time when the dispute was last updated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`. update_time_before must be within the last 180 days and the default is the current time.

        update_time_after : typing.Optional[str]
            The date and time when the dispute was last updated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`. update_time_after must be within the last 180 days and the default is the maximum time (180 days) supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DisputeSearch
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that lists disputes with a full or summary set of details. Default is a summary set of details, which shows the <code>dispute_id</code>, <code>reason</code>, <code>status</code>, <code>dispute_amount</code>, <code>create_time</code>, and <code>update_time</code> fields for each dispute.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes.list()
        """
        _response = self._raw_client.list(
            start_time=start_time,
            disputed_transaction_id=disputed_transaction_id,
            page_size=page_size,
            next_page_token=next_page_token,
            dispute_state=dispute_state,
            update_time_before=update_time_before,
            update_time_after=update_time_after,
            request_options=request_options,
        )
        return _response.data

    def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Dispute:
        """
        Shows details for a dispute, by ID.<blockquote><strong>Note:</strong> The fields that appear in the response depend on the access. For example, if the merchant requests shows dispute details, the customer's email ID does not appear.</blockquote>

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows dispute details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes.get(
            id="id",
        )
        """
        _response = self._raw_client.get(id, request_options=request_options)
        return _response.data

    def patch(
        self, id: str, *, request: PatchRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[SubsequentAction]:
        """
        Partially updates a dispute, by ID. Seller can update the `communication_detail` value or The partner can add the `partner action` information.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        request : PatchRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SubsequentAction]
            A successfully accepted request returns the HTTP `202 Accepted` status code and a JSON response body that includes a [HATEOAS link](/docs/api/reference/api-responses/#hateoas-links) to the ID of the request. The Clients can choose webhook option as well to receive dispute update notification.

        Examples
        --------
        from fern import FernApi, Patch, PatchOp

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.disputes.patch(
            id="id",
            request=[
                Patch(
                    op=PatchOp.ADD,
                )
            ],
        )
        """
        _response = self._raw_client.patch(id, request=request, request_options=request_options)
        return _response.data


class AsyncDisputesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDisputesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDisputesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDisputesClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        start_time: typing.Optional[str] = None,
        disputed_transaction_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        next_page_token: typing.Optional[str] = None,
        dispute_state: typing.Optional[str] = None,
        update_time_before: typing.Optional[str] = None,
        update_time_after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DisputeSearch:
        """
        Lists disputes with a summary set of details, which shows the <code>dispute_id</code>, <code>reason</code>, <code>status</code>, <code>dispute_state</code>, <code>dispute_life_cycle_stage</code>, <code>dispute_channel</code>, <code>dispute_amount</code>, <code>create_time</code> and <code>update_time</code> fields.<br/><br/>To filter the disputes in the response, specify one or more optional query parameters. To limit the number of disputes in the response, specify the <code>page_size</code> query parameter.<br/><br/>To list multiple disputes, set these query parameters in the request:<ul><li><code>page_size=2</code></li><li><code>start_time</code> instead of <code>disputed_transaction_id</code></li></ul><br/>If the response contains more than two disputes, it lists two disputes and includes a HATEOAS link to the next page of results.

        Parameters
        ----------
        start_time : typing.Optional[str]
            Filters the disputes in the response by a creation date and time. The start time must be within the last 180 days. Value is in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.<br/><br/>You can specify either but not both the `start_time` and `disputed_transaction_id` query parameters.

        disputed_transaction_id : typing.Optional[str]
            Filters the disputes in the response by a transaction, by ID.<br/><br/>You can specify either but not both the `start_time` and `disputed_transaction_id` query parameter.

        page_size : typing.Optional[int]
            Limits the number of disputes in the response to this value.

        next_page_token : typing.Optional[str]
            The token that describes the next page of results to fetch. The <a href="/docs/api/customer-disputes/v1/#disputes_list">list disputes</a> call returns this token in the HATEOAS links in the response.

        dispute_state : typing.Optional[str]
            Filters the disputes in the response by a state. Separate multiple values with a comma (`,`). When you specify more than one dispute_state, the response lists disputes that belong to any of the specified dispute_state.

        update_time_before : typing.Optional[str]
            The date and time when the dispute was last updated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`. update_time_before must be within the last 180 days and the default is the current time.

        update_time_after : typing.Optional[str]
            The date and time when the dispute was last updated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`. update_time_after must be within the last 180 days and the default is the maximum time (180 days) supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DisputeSearch
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that lists disputes with a full or summary set of details. Default is a summary set of details, which shows the <code>dispute_id</code>, <code>reason</code>, <code>status</code>, <code>dispute_amount</code>, <code>create_time</code>, and <code>update_time</code> fields for each dispute.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            start_time=start_time,
            disputed_transaction_id=disputed_transaction_id,
            page_size=page_size,
            next_page_token=next_page_token,
            dispute_state=dispute_state,
            update_time_before=update_time_before,
            update_time_after=update_time_after,
            request_options=request_options,
        )
        return _response.data

    async def get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Dispute:
        """
        Shows details for a dispute, by ID.<blockquote><strong>Note:</strong> The fields that appear in the response depend on the access. For example, if the merchant requests shows dispute details, the customer's email ID does not appear.</blockquote>

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows dispute details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes.get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(id, request_options=request_options)
        return _response.data

    async def patch(
        self, id: str, *, request: PatchRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[SubsequentAction]:
        """
        Partially updates a dispute, by ID. Seller can update the `communication_detail` value or The partner can add the `partner action` information.

        Parameters
        ----------
        id : str
            The ID of the dispute for which to provide the supporting information.

        request : PatchRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SubsequentAction]
            A successfully accepted request returns the HTTP `202 Accepted` status code and a JSON response body that includes a [HATEOAS link](/docs/api/reference/api-responses/#hateoas-links) to the ID of the request. The Clients can choose webhook option as well to receive dispute update notification.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Patch, PatchOp

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes.patch(
                id="id",
                request=[
                    Patch(
                        op=PatchOp.ADD,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch(id, request=request, request_options=request_options)
        return _response.data
