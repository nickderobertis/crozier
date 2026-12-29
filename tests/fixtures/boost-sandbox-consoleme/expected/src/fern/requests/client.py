

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.change_model_array import ChangeModelArray
from ..types.comment_model import CommentModel
from ..types.extended_request_model import ExtendedRequestModel
from ..types.request_model import RequestModel
from ..types.request_model_principal import RequestModelPrincipal
from ..types.request_model_request_status import RequestModelRequestStatus
from ..types.user_model import UserModel
from .raw_client import AsyncRawRequestsClient, RawRequestsClient


OMIT = typing.cast(typing.Any, ...)


class RequestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRequestsClient
        """
        return self._raw_client

    def submit_a_new_request(
        self,
        *,
        changes: ChangeModelArray,
        justification: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        changes : ChangeModelArray

        justification : typing.Optional[str]

        dry_run : typing.Optional[bool]

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            Created

        Examples
        --------
        from fern import (
            AwsResourcePrincipalModel,
            ChangeModelArray,
            FernApi,
            InlinePolicyChangeModel,
            PrincipalModelPrincipalType,
        )

        client = FernApi()
        client.requests.submit_a_new_request(
            changes=ChangeModelArray(
                changes=[
                    InlinePolicyChangeModel(
                        principal=AwsResourcePrincipalModel(
                            principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                            principal_arn="arn:aws:iam::123456789012:role/exampleRole",
                        ),
                        change_type="change_type",
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.submit_a_new_request(
            changes=changes,
            justification=justification,
            dry_run=dry_run,
            admin_auto_approve=admin_auto_approve,
            request_options=request_options,
        )
        return _response.data

    def get_a_list_of_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RequestModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RequestModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.requests.get_a_list_of_requests()
        """
        _response = self._raw_client.get_a_list_of_requests(request_options=request_options)
        return _response.data

    def get_details_about_a_request(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.requests.get_details_about_a_request(
            request_id="16fd2706-8baf-433b-82eb-8c7fada847da",
        )
        """
        _response = self._raw_client.get_details_about_a_request(request_id, request_options=request_options)
        return _response.data

    def update_a_request(
        self,
        request_id: str,
        *,
        changes: ChangeModelArray,
        principal: RequestModelPrincipal,
        timestamp: dt.datetime,
        requester_email: str,
        request_status: RequestModelRequestStatus,
        requester_info: typing.Optional[UserModel] = OMIT,
        reviewer: typing.Optional[str] = OMIT,
        comments: typing.Optional[typing.Sequence[CommentModel]] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        justification: typing.Optional[str] = OMIT,
        approvers: typing.Optional[typing.Sequence[str]] = OMIT,
        cross_account: typing.Optional[bool] = OMIT,
        arn_url: typing.Optional[str] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        request_id : str

        changes : ChangeModelArray

        principal : RequestModelPrincipal

        timestamp : dt.datetime

        requester_email : str

        request_status : RequestModelRequestStatus

        requester_info : typing.Optional[UserModel]

        reviewer : typing.Optional[str]

        comments : typing.Optional[typing.Sequence[CommentModel]]

        id : typing.Optional[str]

        request_url : typing.Optional[str]

        justification : typing.Optional[str]

        approvers : typing.Optional[typing.Sequence[str]]
            list of approvers, derived from approvers of `resource`s in `changes`

        cross_account : typing.Optional[bool]
            if true, the request touches cross-account resources

        arn_url : typing.Optional[str]
            the principal arn's URL

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            OK

        Examples
        --------
        import datetime

        from fern import (
            AwsResourcePrincipalModel,
            ChangeModelArray,
            FernApi,
            InlinePolicyChangeModel,
            PrincipalModelPrincipalType,
            RequestModelRequestStatus,
        )

        client = FernApi()
        client.requests.update_a_request(
            request_id="16fd2706-8baf-433b-82eb-8c7fada847da",
            principal=AwsResourcePrincipalModel(
                principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                principal_arn="arn:aws:iam::123456789012:role/exampleRole",
            ),
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            requester_email="requester_email",
            request_status=RequestModelRequestStatus.PENDING,
            changes=ChangeModelArray(
                changes=[
                    InlinePolicyChangeModel(
                        principal=AwsResourcePrincipalModel(
                            principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                            principal_arn="arn:aws:iam::123456789012:role/exampleRole",
                        ),
                        change_type="change_type",
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.update_a_request(
            request_id,
            changes=changes,
            principal=principal,
            timestamp=timestamp,
            requester_email=requester_email,
            request_status=request_status,
            requester_info=requester_info,
            reviewer=reviewer,
            comments=comments,
            id=id,
            request_url=request_url,
            justification=justification,
            approvers=approvers,
            cross_account=cross_account,
            arn_url=arn_url,
            admin_auto_approve=admin_auto_approve,
            request_options=request_options,
        )
        return _response.data


class AsyncRequestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRequestsClient
        """
        return self._raw_client

    async def submit_a_new_request(
        self,
        *,
        changes: ChangeModelArray,
        justification: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        changes : ChangeModelArray

        justification : typing.Optional[str]

        dry_run : typing.Optional[bool]

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            Created

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AwsResourcePrincipalModel,
            ChangeModelArray,
            InlinePolicyChangeModel,
            PrincipalModelPrincipalType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.requests.submit_a_new_request(
                changes=ChangeModelArray(
                    changes=[
                        InlinePolicyChangeModel(
                            principal=AwsResourcePrincipalModel(
                                principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                                principal_arn="arn:aws:iam::123456789012:role/exampleRole",
                            ),
                            change_type="change_type",
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_a_new_request(
            changes=changes,
            justification=justification,
            dry_run=dry_run,
            admin_auto_approve=admin_auto_approve,
            request_options=request_options,
        )
        return _response.data

    async def get_a_list_of_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RequestModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RequestModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.requests.get_a_list_of_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_requests(request_options=request_options)
        return _response.data

    async def get_details_about_a_request(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.requests.get_details_about_a_request(
                request_id="16fd2706-8baf-433b-82eb-8c7fada847da",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_a_request(request_id, request_options=request_options)
        return _response.data

    async def update_a_request(
        self,
        request_id: str,
        *,
        changes: ChangeModelArray,
        principal: RequestModelPrincipal,
        timestamp: dt.datetime,
        requester_email: str,
        request_status: RequestModelRequestStatus,
        requester_info: typing.Optional[UserModel] = OMIT,
        reviewer: typing.Optional[str] = OMIT,
        comments: typing.Optional[typing.Sequence[CommentModel]] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_url: typing.Optional[str] = OMIT,
        justification: typing.Optional[str] = OMIT,
        approvers: typing.Optional[typing.Sequence[str]] = OMIT,
        cross_account: typing.Optional[bool] = OMIT,
        arn_url: typing.Optional[str] = OMIT,
        admin_auto_approve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExtendedRequestModel:
        """
        Parameters
        ----------
        request_id : str

        changes : ChangeModelArray

        principal : RequestModelPrincipal

        timestamp : dt.datetime

        requester_email : str

        request_status : RequestModelRequestStatus

        requester_info : typing.Optional[UserModel]

        reviewer : typing.Optional[str]

        comments : typing.Optional[typing.Sequence[CommentModel]]

        id : typing.Optional[str]

        request_url : typing.Optional[str]

        justification : typing.Optional[str]

        approvers : typing.Optional[typing.Sequence[str]]
            list of approvers, derived from approvers of `resource`s in `changes`

        cross_account : typing.Optional[bool]
            if true, the request touches cross-account resources

        arn_url : typing.Optional[str]
            the principal arn's URL

        admin_auto_approve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedRequestModel
            OK

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            AwsResourcePrincipalModel,
            ChangeModelArray,
            InlinePolicyChangeModel,
            PrincipalModelPrincipalType,
            RequestModelRequestStatus,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.requests.update_a_request(
                request_id="16fd2706-8baf-433b-82eb-8c7fada847da",
                principal=AwsResourcePrincipalModel(
                    principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                    principal_arn="arn:aws:iam::123456789012:role/exampleRole",
                ),
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                requester_email="requester_email",
                request_status=RequestModelRequestStatus.PENDING,
                changes=ChangeModelArray(
                    changes=[
                        InlinePolicyChangeModel(
                            principal=AwsResourcePrincipalModel(
                                principal_type=PrincipalModelPrincipalType.AWS_RESOURCE,
                                principal_arn="arn:aws:iam::123456789012:role/exampleRole",
                            ),
                            change_type="change_type",
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_request(
            request_id,
            changes=changes,
            principal=principal,
            timestamp=timestamp,
            requester_email=requester_email,
            request_status=request_status,
            requester_info=requester_info,
            reviewer=reviewer,
            comments=comments,
            id=id,
            request_url=request_url,
            justification=justification,
            approvers=approvers,
            cross_account=cross_account,
            arn_url=arn_url,
            admin_auto_approve=admin_auto_approve,
            request_options=request_options,
        )
        return _response.data
