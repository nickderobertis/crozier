

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page import Page
from ..types.page_activation_type import PageActivationType
from ..types.page_category import PageCategory
from ..types.page_page_type import PagePageType
from .raw_client import AsyncRawPagesClient, RawPagesClient
from .types.page_update_activation_type import PageUpdateActivationType
from .types.page_update_category import PageUpdateCategory
from .types.page_update_page_type import PageUpdatePageType


OMIT = typing.cast(typing.Any, ...)


class PagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPagesClient
        """
        return self._raw_client

    def list_pages(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Page]:
        """
        List all Pages for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Pages for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Page]
            Return Project Pages info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pages.list_pages(
            project_id=1,
        )
        """
        _response = self._raw_client.list_pages(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_page(
        self,
        *,
        edit_url: str,
        name: str,
        project_id: int,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        page_type: typing.Optional[PagePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Create a new Page in a provided Project

        Parameters
        ----------
        edit_url : str
            URL of the Page

        name : str
            Name of the Page

        project_id : int
            ID of the Page's Project

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page has been archived

        category : typing.Optional[PageCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        created : typing.Optional[dt.datetime]
            Date created

        id : typing.Optional[int]
            The unique identifier of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        page_type : typing.Optional[PagePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return the created Page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pages.create_page(
            edit_url="https://www.optimizely.com",
            name="Home Page",
            project_id=1000,
        )
        """
        _response = self._raw_client.create_page(
            edit_url=edit_url,
            name=name,
            project_id=project_id,
            activation_code=activation_code,
            activation_type=activation_type,
            archived=archived,
            category=category,
            conditions=conditions,
            created=created,
            id=id,
            key=key,
            last_modified=last_modified,
            page_type=page_type,
            request_options=request_options,
        )
        return _response.data

    def get_page(self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Page:
        """
        Get metadata for a single Page.

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return Page info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pages.get_page(
            page_id=1,
        )
        """
        _response = self._raw_client.get_page(page_id, request_options=request_options)
        return _response.data

    def delete_page(self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a Page within a Project by ID

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pages.delete_page(
            page_id=1,
        )
        """
        _response = self._raw_client.delete_page(page_id, request_options=request_options)
        return _response.data

    def update_page(
        self,
        page_id: int,
        *,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageUpdateActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageUpdateCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_type: typing.Optional[PageUpdatePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Update a Page in a provided Project

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to change

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageUpdateActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page is archived

        category : typing.Optional[PageUpdateCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        edit_url : typing.Optional[str]
            URL of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        name : typing.Optional[str]
            Page Name

        page_type : typing.Optional[PageUpdatePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return the updated Page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.pages.update_page(
            page_id=1,
        )
        """
        _response = self._raw_client.update_page(
            page_id,
            activation_code=activation_code,
            activation_type=activation_type,
            archived=archived,
            category=category,
            conditions=conditions,
            edit_url=edit_url,
            key=key,
            name=name,
            page_type=page_type,
            request_options=request_options,
        )
        return _response.data


class AsyncPagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPagesClient
        """
        return self._raw_client

    async def list_pages(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Page]:
        """
        List all Pages for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Pages for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Page]
            Return Project Pages info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pages.list_pages(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_pages(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_page(
        self,
        *,
        edit_url: str,
        name: str,
        project_id: int,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[int] = OMIT,
        key: typing.Optional[str] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        page_type: typing.Optional[PagePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Create a new Page in a provided Project

        Parameters
        ----------
        edit_url : str
            URL of the Page

        name : str
            Name of the Page

        project_id : int
            ID of the Page's Project

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page has been archived

        category : typing.Optional[PageCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        created : typing.Optional[dt.datetime]
            Date created

        id : typing.Optional[int]
            The unique identifier of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        page_type : typing.Optional[PagePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return the created Page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pages.create_page(
                edit_url="https://www.optimizely.com",
                name="Home Page",
                project_id=1000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_page(
            edit_url=edit_url,
            name=name,
            project_id=project_id,
            activation_code=activation_code,
            activation_type=activation_type,
            archived=archived,
            category=category,
            conditions=conditions,
            created=created,
            id=id,
            key=key,
            last_modified=last_modified,
            page_type=page_type,
            request_options=request_options,
        )
        return _response.data

    async def get_page(self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Page:
        """
        Get metadata for a single Page.

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return Page info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pages.get_page(
                page_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_page(page_id, request_options=request_options)
        return _response.data

    async def delete_page(self, page_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a Page within a Project by ID

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pages.delete_page(
                page_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_page(page_id, request_options=request_options)
        return _response.data

    async def update_page(
        self,
        page_id: int,
        *,
        activation_code: typing.Optional[str] = OMIT,
        activation_type: typing.Optional[PageUpdateActivationType] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[PageUpdateCategory] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        edit_url: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_type: typing.Optional[PageUpdatePageType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Update a Page in a provided Project

        Parameters
        ----------
        page_id : int
            The Page ID of the Page you want to change

        activation_code : typing.Optional[str]
            Stringified Javascript function that determines when the Page is activated. Only required when activation_type is 'polling' or 'callback'.

        activation_type : typing.Optional[PageUpdateActivationType]
            Page activation type is a trigger that determines when the page is activated. Triggers tell Optimizely when to start checking whether certain conditions are true
            'Immediate' activation mode activates the page as soon as the snippet loads.
            'Polling' activation mode polls every 50ms until 'activation_code' evaluates to True, then activates the page.
            'Callback' activation mode activates the page when the event defined by 'activation_code' is triggered.
            'Manual' activation mode requires code within the subject app to explicitly trigger page activation.
            'DOM Changed' sets the page to trigger when the DOM changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).
            'URL Changed' sets the page to trigger when the URL changes [Learn more](https://help.optimizely.com/Build_Campaigns_and_Experiments/Support_for_dynamic_websites%3A_Use_Optimizely_on_single_page_applications#Triggers).

        archived : typing.Optional[bool]
            Whether the Page is archived

        category : typing.Optional[PageUpdateCategory]
            The category this Page is grouped under

        conditions : typing.Optional[str]
            Stringified array of the conditions that activate the Page. The array contains Page Condition JSON dicts joined by "and" and "or".
            Each individual Page Condition dict has format {"type": "url", "match_type": <match_type>, "value": <value>} where match_types are:
            "simple" match type will match if "value" matches the hostname and path of the Page URL.
            "exact" match type will match only an exact string match between "value" and the Page URL.
            "substring" match type will match if "value" is a substring of the Page URL.
            "regex" match type will match if "value" is a regular expression match for the Page URL.

        edit_url : typing.Optional[str]
            URL of the Page

        key : typing.Optional[str]
            Unique string identifier for this Page within the Project

        name : typing.Optional[str]
            Page Name

        page_type : typing.Optional[PageUpdatePageType]
            Type of Page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            Return the updated Page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pages.update_page(
                page_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_page(
            page_id,
            activation_code=activation_code,
            activation_type=activation_type,
            archived=archived,
            category=category,
            conditions=conditions,
            edit_url=edit_url,
            key=key,
            name=name,
            page_type=page_type,
            request_options=request_options,
        )
        return _response.data
