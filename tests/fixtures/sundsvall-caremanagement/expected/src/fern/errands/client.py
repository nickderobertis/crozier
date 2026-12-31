

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.count_response import CountResponse
from ..types.errand import Errand
from ..types.find_errands_response import FindErrandsResponse
from .raw_client import AsyncRawErrandsClient, RawErrandsClient


OMIT = typing.cast(typing.Any, ...)


class ErrandsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrandsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrandsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrandsClient
        """
        return self._raw_client

    def find_errands(
        self,
        municipality_id: str,
        namespace: str,
        *,
        filter: typing.Optional[str] = None,
        has_unacknowledged_notifications: typing.Optional[bool] = None,
        notification_owner_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FindErrandsResponse:
        """
        Query for errands with optional spring-filter expression

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)

        has_unacknowledged_notifications : typing.Optional[bool]
            When true, only errands that have at least one unacknowledged notification are returned. Combine with notificationOwnerId to scope to a single recipient.

        notification_owner_id : typing.Optional[str]
            Scopes the unacknowledged-notification filter to notifications addressed to this recipient (caseworker). Only applied when hasUnacknowledgedNotifications=true.

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindErrandsResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.find_errands(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            filter="status:'NEW' and created>'2024-01-01T00:00:00.000+01:00'",
            notification_owner_id="jane01doe",
        )
        """
        _response = self._raw_client.find_errands(
            municipality_id,
            namespace,
            filter=filter,
            has_unacknowledged_notifications=has_unacknowledged_notifications,
            notification_owner_id=notification_owner_id,
            page=page,
            size=size,
            sort=sort,
            request_options=request_options,
        )
        return _response.data

    def create_errand(
        self,
        municipality_id_: str,
        namespace_: str,
        *,
        id: typing.Optional[str] = OMIT,
        municipality_id: typing.Optional[str] = OMIT,
        namespace: typing.Optional[str] = OMIT,
        errand_number: typing.Optional[str] = OMIT,
        type_slug: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        priority: typing.Optional[str] = OMIT,
        reporter_user_id: typing.Optional[str] = OMIT,
        assigned_user_id: typing.Optional[str] = OMIT,
        applicant_name: typing.Optional[str] = OMIT,
        process_definition_name: typing.Optional[str] = OMIT,
        process_instance_id: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        touched: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new errand

        Parameters
        ----------
        municipality_id_ : str
            Municipality id

        namespace_ : str
            Namespace

        id : typing.Optional[str]
            Unique identifier of the errand

        municipality_id : typing.Optional[str]
            Municipality id

        namespace : typing.Optional[str]
            Namespace

        errand_number : typing.Optional[str]
            Human-readable errand number

        type_slug : typing.Optional[str]
            Errand type slug. Types whose module owns a dedicated create endpoint (e.g. financial-assistance) are rejected on this generic endpoint and must be created through that endpoint; any other slug is accepted as-is.

        title : typing.Optional[str]
            Title for the errand

        status : typing.Optional[str]
            Status of the errand

        description : typing.Optional[str]
            Description of the errand

        priority : typing.Optional[str]
            Priority of the errand

        reporter_user_id : typing.Optional[str]
            User id of the reporter

        assigned_user_id : typing.Optional[str]
            User id of the assignee

        applicant_name : typing.Optional[str]
            Denormalized display name of the errand's applicant, maintained from the APPLICANT stakeholder. Sortable and searchable on the errand list (e.g. ?sort=applicantName,asc). Null for errand types with no applicant.

        process_definition_name : typing.Optional[str]
            Name of the Operaton process definition associated with the errand. Recorded on the errand; the core create endpoint does not itself start a process — process start, when applicable, is handled per errand type by a type module reacting to the errand-created domain event.

        process_instance_id : typing.Optional[str]
            Id of the Operaton process instance started for this errand

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        touched : typing.Optional[dt.datetime]
            Touched timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.create_errand(
            municipality_id_="municipalityId",
            namespace_="MY_NAMESPACE",
        )
        """
        _response = self._raw_client.create_errand(
            municipality_id_,
            namespace_,
            id=id,
            municipality_id=municipality_id,
            namespace=namespace,
            errand_number=errand_number,
            type_slug=type_slug,
            title=title,
            status=status,
            description=description,
            priority=priority,
            reporter_user_id=reporter_user_id,
            assigned_user_id=assigned_user_id,
            applicant_name=applicant_name,
            process_definition_name=process_definition_name,
            process_instance_id=process_instance_id,
            created=created,
            modified=modified,
            touched=touched,
            request_options=request_options,
        )
        return _response.data

    def read_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Errand:
        """
        Fetches the errand that matches the provided id

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Errand
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.read_errand(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_errand(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    def delete_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the errand

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.delete_errand(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.delete_errand(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def update_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        priority: typing.Optional[str] = OMIT,
        reporter_user_id: typing.Optional[str] = OMIT,
        assigned_user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Patches the errand with the supplied attributes

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        title : typing.Optional[str]
            Title for the errand

        status : typing.Optional[str]
            Status of the errand

        description : typing.Optional[str]
            Description of the errand

        priority : typing.Optional[str]
            Priority of the errand

        reporter_user_id : typing.Optional[str]
            User id of the reporter

        assigned_user_id : typing.Optional[str]
            User id of the assignee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.update_errand(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.update_errand(
            municipality_id,
            namespace,
            errand_id,
            title=title,
            status=status,
            description=description,
            priority=priority,
            reporter_user_id=reporter_user_id,
            assigned_user_id=assigned_user_id,
            request_options=request_options,
        )
        return _response.data

    def count_errands(
        self,
        municipality_id: str,
        namespace: str,
        *,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Counts errands matching the optional spring-filter expression

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errands.count_errands(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            filter="status:'NEW' and created>'2024-01-01T00:00:00.000+01:00'",
        )
        """
        _response = self._raw_client.count_errands(
            municipality_id, namespace, filter=filter, request_options=request_options
        )
        return _response.data


class AsyncErrandsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrandsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrandsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrandsClient
        """
        return self._raw_client

    async def find_errands(
        self,
        municipality_id: str,
        namespace: str,
        *,
        filter: typing.Optional[str] = None,
        has_unacknowledged_notifications: typing.Optional[bool] = None,
        notification_owner_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FindErrandsResponse:
        """
        Query for errands with optional spring-filter expression

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)

        has_unacknowledged_notifications : typing.Optional[bool]
            When true, only errands that have at least one unacknowledged notification are returned. Combine with notificationOwnerId to scope to a single recipient.

        notification_owner_id : typing.Optional[str]
            Scopes the unacknowledged-notification filter to notifications addressed to this recipient (caseworker). Only applied when hasUnacknowledgedNotifications=true.

        page : typing.Optional[int]
            Zero-based page index (0..N)

        size : typing.Optional[int]
            The size of the page to be returned

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindErrandsResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.find_errands(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                filter="status:'NEW' and created>'2024-01-01T00:00:00.000+01:00'",
                notification_owner_id="jane01doe",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_errands(
            municipality_id,
            namespace,
            filter=filter,
            has_unacknowledged_notifications=has_unacknowledged_notifications,
            notification_owner_id=notification_owner_id,
            page=page,
            size=size,
            sort=sort,
            request_options=request_options,
        )
        return _response.data

    async def create_errand(
        self,
        municipality_id_: str,
        namespace_: str,
        *,
        id: typing.Optional[str] = OMIT,
        municipality_id: typing.Optional[str] = OMIT,
        namespace: typing.Optional[str] = OMIT,
        errand_number: typing.Optional[str] = OMIT,
        type_slug: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        priority: typing.Optional[str] = OMIT,
        reporter_user_id: typing.Optional[str] = OMIT,
        assigned_user_id: typing.Optional[str] = OMIT,
        applicant_name: typing.Optional[str] = OMIT,
        process_definition_name: typing.Optional[str] = OMIT,
        process_instance_id: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        touched: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new errand

        Parameters
        ----------
        municipality_id_ : str
            Municipality id

        namespace_ : str
            Namespace

        id : typing.Optional[str]
            Unique identifier of the errand

        municipality_id : typing.Optional[str]
            Municipality id

        namespace : typing.Optional[str]
            Namespace

        errand_number : typing.Optional[str]
            Human-readable errand number

        type_slug : typing.Optional[str]
            Errand type slug. Types whose module owns a dedicated create endpoint (e.g. financial-assistance) are rejected on this generic endpoint and must be created through that endpoint; any other slug is accepted as-is.

        title : typing.Optional[str]
            Title for the errand

        status : typing.Optional[str]
            Status of the errand

        description : typing.Optional[str]
            Description of the errand

        priority : typing.Optional[str]
            Priority of the errand

        reporter_user_id : typing.Optional[str]
            User id of the reporter

        assigned_user_id : typing.Optional[str]
            User id of the assignee

        applicant_name : typing.Optional[str]
            Denormalized display name of the errand's applicant, maintained from the APPLICANT stakeholder. Sortable and searchable on the errand list (e.g. ?sort=applicantName,asc). Null for errand types with no applicant.

        process_definition_name : typing.Optional[str]
            Name of the Operaton process definition associated with the errand. Recorded on the errand; the core create endpoint does not itself start a process — process start, when applicable, is handled per errand type by a type module reacting to the errand-created domain event.

        process_instance_id : typing.Optional[str]
            Id of the Operaton process instance started for this errand

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        touched : typing.Optional[dt.datetime]
            Touched timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.create_errand(
                municipality_id_="municipalityId",
                namespace_="MY_NAMESPACE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_errand(
            municipality_id_,
            namespace_,
            id=id,
            municipality_id=municipality_id,
            namespace=namespace,
            errand_number=errand_number,
            type_slug=type_slug,
            title=title,
            status=status,
            description=description,
            priority=priority,
            reporter_user_id=reporter_user_id,
            assigned_user_id=assigned_user_id,
            applicant_name=applicant_name,
            process_definition_name=process_definition_name,
            process_instance_id=process_instance_id,
            created=created,
            modified=modified,
            touched=touched,
            request_options=request_options,
        )
        return _response.data

    async def read_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Errand:
        """
        Fetches the errand that matches the provided id

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Errand
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.read_errand(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_errand(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def delete_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the errand

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.delete_errand(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_errand(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def update_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        priority: typing.Optional[str] = OMIT,
        reporter_user_id: typing.Optional[str] = OMIT,
        assigned_user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Patches the errand with the supplied attributes

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        title : typing.Optional[str]
            Title for the errand

        status : typing.Optional[str]
            Status of the errand

        description : typing.Optional[str]
            Description of the errand

        priority : typing.Optional[str]
            Priority of the errand

        reporter_user_id : typing.Optional[str]
            User id of the reporter

        assigned_user_id : typing.Optional[str]
            User id of the assignee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.update_errand(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_errand(
            municipality_id,
            namespace,
            errand_id,
            title=title,
            status=status,
            description=description,
            priority=priority,
            reporter_user_id=reporter_user_id,
            assigned_user_id=assigned_user_id,
            request_options=request_options,
        )
        return _response.data

    async def count_errands(
        self,
        municipality_id: str,
        namespace: str,
        *,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CountResponse:
        """
        Counts errands matching the optional spring-filter expression

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        filter : typing.Optional[str]
            Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CountResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errands.count_errands(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                filter="status:'NEW' and created>'2024-01-01T00:00:00.000+01:00'",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_errands(
            municipality_id, namespace, filter=filter, request_options=request_options
        )
        return _response.data
