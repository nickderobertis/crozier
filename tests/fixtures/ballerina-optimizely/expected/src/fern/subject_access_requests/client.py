

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.subject_access_request import SubjectAccessRequest
from ..types.subject_access_request_data_type import SubjectAccessRequestDataType
from ..types.subject_access_request_identifier_type import SubjectAccessRequestIdentifierType
from ..types.subject_access_request_request_type import SubjectAccessRequestRequestType
from ..types.subject_access_request_status import SubjectAccessRequestStatus
from .raw_client import AsyncRawSubjectAccessRequestsClient, RawSubjectAccessRequestsClient


OMIT = typing.cast(typing.Any, ...)


class SubjectAccessRequestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubjectAccessRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubjectAccessRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubjectAccessRequestsClient
        """
        return self._raw_client

    def list_sar_requests_by_account(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SubjectAccessRequest]:
        """
        Fetch Subject Access Requests submitted from your account

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SubjectAccessRequest]
            Return Subject Access Request info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subject_access_requests.list_sar_requests_by_account()
        """
        _response = self._raw_client.list_sar_requests_by_account(
            per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_sar_request(
        self,
        *,
        data_type: SubjectAccessRequestDataType,
        identifier: str,
        identifier_type: SubjectAccessRequestIdentifierType,
        request_type: SubjectAccessRequestRequestType,
        account_id: typing.Optional[int] = OMIT,
        completed_at_time: typing.Optional[dt.datetime] = OMIT,
        expired_at_time: typing.Optional[dt.datetime] = OMIT,
        export_location: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        processing_started_time: typing.Optional[dt.datetime] = OMIT,
        requested_at_time: typing.Optional[dt.datetime] = OMIT,
        sla_deadline_time: typing.Optional[dt.datetime] = OMIT,
        status: typing.Optional[SubjectAccessRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubjectAccessRequest:
        """
        Create a Subject Access Request

        Parameters
        ----------
        data_type : SubjectAccessRequestDataType
            <p>The type of data to be accessed or deleted. The two options are:</p>

            <ul>
                <li><code>user</code> - End users (also known as <em>Collaborators</em>) that are added to the accounts of our customers. A user can be a <a href="https://help.optimizely.com/Set_Up_Optimizely/Manage_collaborators_in_Optimizely_X" rel="internal"><u>collaborator</u></a> on multiple accounts.</li>
                <li><code>visitor</code> - Visitors who visit or use our customers’ websites, apps and other digital products. Optimizely stores visitor data to calculate experiment results and to tailor content.</li>
            </ul>

        identifier : str
            The identifier value that you would like us to use when searching. If <code>user</code> was selected in the previous step, the identifier will be the email address for the User.

        identifier_type : SubjectAccessRequestIdentifierType
            <p>User data is identified by the email address used to create the end user account. The endpoint only accepts the <code>email</code> datatype if you selected <code>user</code> for <strong>Datatype</strong>.<br>
            <br>
            If you selected <code>visitor</code> for <strong>data_type</strong>, you can select 5 options for personal identifier types:</p>

            <ul>
                <li>
                <p><code>dcp_id</code> - Any ID used to identify targeting records in Optimizely.</p>
                </li>
                <li>
                <p><code>email</code> - The email address of a visitor.</p>
                </li>
                <li>
                <p><code>fullstack_id</code> - The unique identifier used for Full Stack experiments.</p>
                </li>
                <li>
                <p><code>optimizely_end_user_id</code> - An Optimizely generated user cookie.</p>
                </li>
                <li>
                <p><code>other</code> -&nbsp;Any other identifier that was uploaded to Optimizely.</p>
                </li>
            </ul>

        request_type : SubjectAccessRequestRequestType
            <code>delete</code> - Removes all data within an account that is associated to the identifier defined in the identifier field.
            <br>
            <code>access</code> - Finds all data stored in Optimizely systems associated to the identifier defined in the identifier field and exports it to an AWS S3 bucket for you to access.

        account_id : typing.Optional[int]
            The Account ID for the account the Subject Access Request will be executed.

        completed_at_time : typing.Optional[dt.datetime]
            The time when the request was completed.

        expired_at_time : typing.Optional[dt.datetime]
            Time when the url expires (7 days from the completed_at_time)

        export_location : typing.Optional[str]
            The location to which the data will be exported. The data will be made accessible in a AWS S3 bucket.

        id : typing.Optional[int]
            The Subject Access Request ID.

        processing_started_time : typing.Optional[dt.datetime]
            The time when the processing of the Subject Access Request started.

        requested_at_time : typing.Optional[dt.datetime]
            The time when the Subject Access Request was submitted.

        sla_deadline_time : typing.Optional[dt.datetime]
            The time by which the Subject Access Request must be completed.

        status : typing.Optional[SubjectAccessRequestStatus]
            The status of the Subject Access Request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubjectAccessRequest
            Return the created SubjectAccessRequest

        Examples
        --------
        from fern import (
            FernApi,
            SubjectAccessRequestDataType,
            SubjectAccessRequestIdentifierType,
            SubjectAccessRequestRequestType,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subject_access_requests.create_sar_request(
            data_type=SubjectAccessRequestDataType.USER,
            identifier="test@optimizely.com",
            identifier_type=SubjectAccessRequestIdentifierType.EMAIL,
            request_type=SubjectAccessRequestRequestType.ACCESS,
        )
        """
        _response = self._raw_client.create_sar_request(
            data_type=data_type,
            identifier=identifier,
            identifier_type=identifier_type,
            request_type=request_type,
            account_id=account_id,
            completed_at_time=completed_at_time,
            expired_at_time=expired_at_time,
            export_location=export_location,
            id=id,
            processing_started_time=processing_started_time,
            requested_at_time=requested_at_time,
            sla_deadline_time=sla_deadline_time,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_sar_request(
        self, request_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SubjectAccessRequest:
        """
        Get Subject Access Requests by request id

        Parameters
        ----------
        request_id : int
            The ID of the Subject Access Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubjectAccessRequest
            Return Subject Access Request info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subject_access_requests.get_sar_request(
            request_id=1,
        )
        """
        _response = self._raw_client.get_sar_request(request_id, request_options=request_options)
        return _response.data


class AsyncSubjectAccessRequestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubjectAccessRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubjectAccessRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubjectAccessRequestsClient
        """
        return self._raw_client

    async def list_sar_requests_by_account(
        self,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SubjectAccessRequest]:
        """
        Fetch Subject Access Requests submitted from your account

        Parameters
        ----------
        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SubjectAccessRequest]
            Return Subject Access Request info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subject_access_requests.list_sar_requests_by_account()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sar_requests_by_account(
            per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_sar_request(
        self,
        *,
        data_type: SubjectAccessRequestDataType,
        identifier: str,
        identifier_type: SubjectAccessRequestIdentifierType,
        request_type: SubjectAccessRequestRequestType,
        account_id: typing.Optional[int] = OMIT,
        completed_at_time: typing.Optional[dt.datetime] = OMIT,
        expired_at_time: typing.Optional[dt.datetime] = OMIT,
        export_location: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        processing_started_time: typing.Optional[dt.datetime] = OMIT,
        requested_at_time: typing.Optional[dt.datetime] = OMIT,
        sla_deadline_time: typing.Optional[dt.datetime] = OMIT,
        status: typing.Optional[SubjectAccessRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubjectAccessRequest:
        """
        Create a Subject Access Request

        Parameters
        ----------
        data_type : SubjectAccessRequestDataType
            <p>The type of data to be accessed or deleted. The two options are:</p>

            <ul>
                <li><code>user</code> - End users (also known as <em>Collaborators</em>) that are added to the accounts of our customers. A user can be a <a href="https://help.optimizely.com/Set_Up_Optimizely/Manage_collaborators_in_Optimizely_X" rel="internal"><u>collaborator</u></a> on multiple accounts.</li>
                <li><code>visitor</code> - Visitors who visit or use our customers’ websites, apps and other digital products. Optimizely stores visitor data to calculate experiment results and to tailor content.</li>
            </ul>

        identifier : str
            The identifier value that you would like us to use when searching. If <code>user</code> was selected in the previous step, the identifier will be the email address for the User.

        identifier_type : SubjectAccessRequestIdentifierType
            <p>User data is identified by the email address used to create the end user account. The endpoint only accepts the <code>email</code> datatype if you selected <code>user</code> for <strong>Datatype</strong>.<br>
            <br>
            If you selected <code>visitor</code> for <strong>data_type</strong>, you can select 5 options for personal identifier types:</p>

            <ul>
                <li>
                <p><code>dcp_id</code> - Any ID used to identify targeting records in Optimizely.</p>
                </li>
                <li>
                <p><code>email</code> - The email address of a visitor.</p>
                </li>
                <li>
                <p><code>fullstack_id</code> - The unique identifier used for Full Stack experiments.</p>
                </li>
                <li>
                <p><code>optimizely_end_user_id</code> - An Optimizely generated user cookie.</p>
                </li>
                <li>
                <p><code>other</code> -&nbsp;Any other identifier that was uploaded to Optimizely.</p>
                </li>
            </ul>

        request_type : SubjectAccessRequestRequestType
            <code>delete</code> - Removes all data within an account that is associated to the identifier defined in the identifier field.
            <br>
            <code>access</code> - Finds all data stored in Optimizely systems associated to the identifier defined in the identifier field and exports it to an AWS S3 bucket for you to access.

        account_id : typing.Optional[int]
            The Account ID for the account the Subject Access Request will be executed.

        completed_at_time : typing.Optional[dt.datetime]
            The time when the request was completed.

        expired_at_time : typing.Optional[dt.datetime]
            Time when the url expires (7 days from the completed_at_time)

        export_location : typing.Optional[str]
            The location to which the data will be exported. The data will be made accessible in a AWS S3 bucket.

        id : typing.Optional[int]
            The Subject Access Request ID.

        processing_started_time : typing.Optional[dt.datetime]
            The time when the processing of the Subject Access Request started.

        requested_at_time : typing.Optional[dt.datetime]
            The time when the Subject Access Request was submitted.

        sla_deadline_time : typing.Optional[dt.datetime]
            The time by which the Subject Access Request must be completed.

        status : typing.Optional[SubjectAccessRequestStatus]
            The status of the Subject Access Request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubjectAccessRequest
            Return the created SubjectAccessRequest

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            SubjectAccessRequestDataType,
            SubjectAccessRequestIdentifierType,
            SubjectAccessRequestRequestType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subject_access_requests.create_sar_request(
                data_type=SubjectAccessRequestDataType.USER,
                identifier="test@optimizely.com",
                identifier_type=SubjectAccessRequestIdentifierType.EMAIL,
                request_type=SubjectAccessRequestRequestType.ACCESS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_sar_request(
            data_type=data_type,
            identifier=identifier,
            identifier_type=identifier_type,
            request_type=request_type,
            account_id=account_id,
            completed_at_time=completed_at_time,
            expired_at_time=expired_at_time,
            export_location=export_location,
            id=id,
            processing_started_time=processing_started_time,
            requested_at_time=requested_at_time,
            sla_deadline_time=sla_deadline_time,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_sar_request(
        self, request_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SubjectAccessRequest:
        """
        Get Subject Access Requests by request id

        Parameters
        ----------
        request_id : int
            The ID of the Subject Access Request

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubjectAccessRequest
            Return Subject Access Request info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subject_access_requests.get_sar_request(
                request_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sar_request(request_id, request_options=request_options)
        return _response.data
