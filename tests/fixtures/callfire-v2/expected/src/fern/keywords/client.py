

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.keyword_config import KeywordConfig
from ..types.keyword_lease import KeywordLease
from ..types.keyword_lease_page import KeywordLeasePage
from ..types.keyword_lease_status import KeywordLeaseStatus
from ..types.keyword_lease_type import KeywordLeaseType
from ..types.keyword_list import KeywordList
from ..types.page import Page
from ..types.text_inbound_config import TextInboundConfig
from .raw_client import AsyncRawKeywordsClient, RawKeywordsClient


OMIT = typing.cast(typing.Any, ...)


class KeywordsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKeywordsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKeywordsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKeywordsClient
        """
        return self._raw_client

    def find_keywords(
        self,
        *,
        keywords: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordList:
        """
        Searches for all keywords available for purchase on the CallFire platform. If a keyword appears in the response, it is available for purchase. List the 'keywords' in a query parameter to search for multiple keywords (at least one keyword should be sent in request). Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        keywords : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A keyword to search for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.find_keywords()
        """
        _response = self._raw_client.find_keywords(keywords=keywords, request_options=request_options)
        return _response.data

    def find_keyword_leases(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordLeasePage:
        """
        Searches for all keywords owned by user. A keyword lease is the ownership information involving a keyword

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            Filter by part of Keyword name or Label name of Keyword

        label_name : typing.Optional[str]
            An exact label name to search by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLeasePage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.find_keyword_leases()
        """
        _response = self._raw_client.find_keyword_leases(
            limit=limit,
            offset=offset,
            filter=filter,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def find_keyword_lease_configs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Searches for all keyword lease configs for the user. Returns a paged list of KeywordConfig

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            Filter by part of Keyword name or Label name of Keyword

        label_name : typing.Optional[str]
            An exact label name to search by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.find_keyword_lease_configs()
        """
        _response = self._raw_client.find_keyword_lease_configs(
            limit=limit,
            offset=offset,
            filter=filter,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def get_keyword_lease_config(
        self,
        keyword: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordConfig:
        """
        Returns a single KeywordConfig instance for a given keyword lease

        Parameters
        ----------
        keyword : str
            A Keyword to get KeywordConfig by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordConfig
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.get_keyword_lease_config(
            keyword="keyword",
        )
        """
        _response = self._raw_client.get_keyword_lease_config(keyword, fields=fields, request_options=request_options)
        return _response.data

    def update_keyword_lease_config(
        self,
        keyword_: str,
        *,
        keyword: typing.Optional[str] = OMIT,
        text_inbound_config: typing.Optional[TextInboundConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a keyword lease configuration. Use this API endpoint to enable/disable inbound SMS forwarding, set forward number. Forward number must be in E.164 format)

        Parameters
        ----------
        keyword_ : str
            To update a keyword lease config

        keyword : typing.Optional[str]
            ~

        text_inbound_config : typing.Optional[TextInboundConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.update_keyword_lease_config(
            keyword_="keyword",
        )
        """
        _response = self._raw_client.update_keyword_lease_config(
            keyword_, keyword=keyword, text_inbound_config=text_inbound_config, request_options=request_options
        )
        return _response.data

    def get_keyword_lease_by_id(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> KeywordLease:
        """
        Get keyword by id

        Parameters
        ----------
        id : int
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLease
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.get_keyword_lease_by_id(
            id=1000000,
        )
        """
        _response = self._raw_client.get_keyword_lease_by_id(id, fields=fields, request_options=request_options)
        return _response.data

    def get_keyword_lease(
        self,
        keyword: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordLease:
        """
        Searches for all keywords owned by user

        Parameters
        ----------
        keyword : str
            Keyword text that a lease is desired for

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLease
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.get_keyword_lease(
            keyword="keyword",
        )
        """
        _response = self._raw_client.get_keyword_lease(keyword, fields=fields, request_options=request_options)
        return _response.data

    def update_keyword_lease(
        self,
        keyword_: str,
        *,
        auto_renew: typing.Optional[bool] = OMIT,
        contact_list_id: typing.Optional[int] = OMIT,
        double_opt_in_enabled: typing.Optional[bool] = OMIT,
        keyword: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        lease_begin: typing.Optional[int] = OMIT,
        lease_end: typing.Optional[int] = OMIT,
        number: typing.Optional[str] = OMIT,
        opt_in_confirmation_message: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        status: typing.Optional[KeywordLeaseStatus] = OMIT,
        type: typing.Optional[KeywordLeaseType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a keyword lease. Turns the autoRenew on/off. Configure double opt in feature. Add/remove contact list from keyword.

        Parameters
        ----------
        keyword_ : str
            To update a keyword lease

        auto_renew : typing.Optional[bool]
            Enables the auto renewal of a keyword lease at the end of each billing cycle

        contact_list_id : typing.Optional[int]
            Existing contact list ID

        double_opt_in_enabled : typing.Optional[bool]
            Enable/disable double opt in feature

        keyword : typing.Optional[str]
            A text used as a keyword

        labels : typing.Optional[typing.Sequence[str]]
            ~

        lease_begin : typing.Optional[int]
            A time of a lease timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        lease_end : typing.Optional[int]
            A date and time when the keyword lease is finishes. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        number : typing.Optional[str]
            A number assigned to keyword. Example: 12132212344

        opt_in_confirmation_message : typing.Optional[str]
            Opt in confirmation message

        short_code : typing.Optional[str]
            A short code assigned to keyword. Example: 67076 (Deprecated - please use number instead)

        status : typing.Optional[KeywordLeaseStatus]
            A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE

        type : typing.Optional[KeywordLeaseType]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.update_keyword_lease(
            keyword_="keyword",
        )
        """
        _response = self._raw_client.update_keyword_lease(
            keyword_,
            auto_renew=auto_renew,
            contact_list_id=contact_list_id,
            double_opt_in_enabled=double_opt_in_enabled,
            keyword=keyword,
            labels=labels,
            lease_begin=lease_begin,
            lease_end=lease_end,
            number=number,
            opt_in_confirmation_message=opt_in_confirmation_message,
            short_code=short_code,
            status=status,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def is_keyword_available(self, keyword: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Searches for the specific keyword to purchase on the CallFire platform. Returns 'true' if keyword is available. Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        keyword : str
            To specify a keyword to search for. Example: SUN, MOON

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.keywords.is_keyword_available(
            keyword="keyword",
        )
        """
        _response = self._raw_client.is_keyword_available(keyword, request_options=request_options)
        return _response.data


class AsyncKeywordsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKeywordsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKeywordsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKeywordsClient
        """
        return self._raw_client

    async def find_keywords(
        self,
        *,
        keywords: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordList:
        """
        Searches for all keywords available for purchase on the CallFire platform. If a keyword appears in the response, it is available for purchase. List the 'keywords' in a query parameter to search for multiple keywords (at least one keyword should be sent in request). Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        keywords : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A keyword to search for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.find_keywords()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_keywords(keywords=keywords, request_options=request_options)
        return _response.data

    async def find_keyword_leases(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordLeasePage:
        """
        Searches for all keywords owned by user. A keyword lease is the ownership information involving a keyword

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            Filter by part of Keyword name or Label name of Keyword

        label_name : typing.Optional[str]
            An exact label name to search by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLeasePage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.find_keyword_leases()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_keyword_leases(
            limit=limit,
            offset=offset,
            filter=filter,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def find_keyword_lease_configs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Page:
        """
        Searches for all keyword lease configs for the user. Returns a paged list of KeywordConfig

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            Filter by part of Keyword name or Label name of Keyword

        label_name : typing.Optional[str]
            An exact label name to search by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Page
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.find_keyword_lease_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_keyword_lease_configs(
            limit=limit,
            offset=offset,
            filter=filter,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def get_keyword_lease_config(
        self,
        keyword: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordConfig:
        """
        Returns a single KeywordConfig instance for a given keyword lease

        Parameters
        ----------
        keyword : str
            A Keyword to get KeywordConfig by

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordConfig
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.get_keyword_lease_config(
                keyword="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_keyword_lease_config(
            keyword, fields=fields, request_options=request_options
        )
        return _response.data

    async def update_keyword_lease_config(
        self,
        keyword_: str,
        *,
        keyword: typing.Optional[str] = OMIT,
        text_inbound_config: typing.Optional[TextInboundConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a keyword lease configuration. Use this API endpoint to enable/disable inbound SMS forwarding, set forward number. Forward number must be in E.164 format)

        Parameters
        ----------
        keyword_ : str
            To update a keyword lease config

        keyword : typing.Optional[str]
            ~

        text_inbound_config : typing.Optional[TextInboundConfig]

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.update_keyword_lease_config(
                keyword_="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_keyword_lease_config(
            keyword_, keyword=keyword, text_inbound_config=text_inbound_config, request_options=request_options
        )
        return _response.data

    async def get_keyword_lease_by_id(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> KeywordLease:
        """
        Get keyword by id

        Parameters
        ----------
        id : int
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLease
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.get_keyword_lease_by_id(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_keyword_lease_by_id(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_keyword_lease(
        self,
        keyword: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeywordLease:
        """
        Searches for all keywords owned by user

        Parameters
        ----------
        keyword : str
            Keyword text that a lease is desired for

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeywordLease
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.get_keyword_lease(
                keyword="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_keyword_lease(keyword, fields=fields, request_options=request_options)
        return _response.data

    async def update_keyword_lease(
        self,
        keyword_: str,
        *,
        auto_renew: typing.Optional[bool] = OMIT,
        contact_list_id: typing.Optional[int] = OMIT,
        double_opt_in_enabled: typing.Optional[bool] = OMIT,
        keyword: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        lease_begin: typing.Optional[int] = OMIT,
        lease_end: typing.Optional[int] = OMIT,
        number: typing.Optional[str] = OMIT,
        opt_in_confirmation_message: typing.Optional[str] = OMIT,
        short_code: typing.Optional[str] = OMIT,
        status: typing.Optional[KeywordLeaseStatus] = OMIT,
        type: typing.Optional[KeywordLeaseType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a keyword lease. Turns the autoRenew on/off. Configure double opt in feature. Add/remove contact list from keyword.

        Parameters
        ----------
        keyword_ : str
            To update a keyword lease

        auto_renew : typing.Optional[bool]
            Enables the auto renewal of a keyword lease at the end of each billing cycle

        contact_list_id : typing.Optional[int]
            Existing contact list ID

        double_opt_in_enabled : typing.Optional[bool]
            Enable/disable double opt in feature

        keyword : typing.Optional[str]
            A text used as a keyword

        labels : typing.Optional[typing.Sequence[str]]
            ~

        lease_begin : typing.Optional[int]
            A time of a lease timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT

        lease_end : typing.Optional[int]
            A date and time when the keyword lease is finishes. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        number : typing.Optional[str]
            A number assigned to keyword. Example: 12132212344

        opt_in_confirmation_message : typing.Optional[str]
            Opt in confirmation message

        short_code : typing.Optional[str]
            A short code assigned to keyword. Example: 67076 (Deprecated - please use number instead)

        status : typing.Optional[KeywordLeaseStatus]
            A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE

        type : typing.Optional[KeywordLeaseType]
            ~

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.update_keyword_lease(
                keyword_="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_keyword_lease(
            keyword_,
            auto_renew=auto_renew,
            contact_list_id=contact_list_id,
            double_opt_in_enabled=double_opt_in_enabled,
            keyword=keyword,
            labels=labels,
            lease_begin=lease_begin,
            lease_end=lease_end,
            number=number,
            opt_in_confirmation_message=opt_in_confirmation_message,
            short_code=short_code,
            status=status,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def is_keyword_available(
        self, keyword: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Searches for the specific keyword to purchase on the CallFire platform. Returns 'true' if keyword is available. Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        keyword : str
            To specify a keyword to search for. Example: SUN, MOON

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.keywords.is_keyword_available(
                keyword="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.is_keyword_available(keyword, request_options=request_options)
        return _response.data
