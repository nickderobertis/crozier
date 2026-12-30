

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.call_tracking_config import CallTrackingConfig
from ..types.ivr_inbound_config import IvrInboundConfig
from ..types.number_config import NumberConfig
from ..types.number_config_config_type import NumberConfigConfigType
from ..types.number_config_page import NumberConfigPage
from ..types.number_lease import NumberLease
from ..types.number_lease_call_feature_status import NumberLeaseCallFeatureStatus
from ..types.number_lease_page import NumberLeasePage
from ..types.number_lease_status import NumberLeaseStatus
from ..types.number_lease_text_feature_status import NumberLeaseTextFeatureStatus
from ..types.number_lease_type import NumberLeaseType
from ..types.number_list import NumberList
from ..types.region import Region
from ..types.region_page import RegionPage
from ..types.text_inbound_config import TextInboundConfig
from .raw_client import AsyncRawNumbersClient, RawNumbersClient


OMIT = typing.cast(typing.Any, ...)


class NumbersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNumbersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNumbersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNumbersClient
        """
        return self._raw_client

    def find_number_leases(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        toll_free: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberLeasePage:
        """
        Searches for all numbers leased by account user. This API is useful for finding all numbers currently owned by the user. Returns a paged list of number leases.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        label_name : typing.Optional[str]
            A label name

        toll_free : typing.Optional[bool]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberLeasePage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.find_number_leases()
        """
        _response = self._raw_client.find_number_leases(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            label_name=label_name,
            toll_free=toll_free,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def find_number_lease_configs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberConfigPage:
        """
        Searches for all number lease configs for the user. Returns a paged list of NumberConfig

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        label_name : typing.Optional[str]
            A label name

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberConfigPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.find_number_lease_configs()
        """
        _response = self._raw_client.find_number_lease_configs(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def get_number_lease_config(
        self,
        number: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberConfig:
        """
        Returns a single NumberConfig instance for a given number lease

        Parameters
        ----------
        number : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberConfig
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.get_number_lease_config(
            number="number",
        )
        """
        _response = self._raw_client.get_number_lease_config(number, fields=fields, request_options=request_options)
        return _response.data

    def update_number_lease_config(
        self,
        number_: str,
        *,
        call_tracking_config: typing.Optional[CallTrackingConfig] = OMIT,
        config_type: typing.Optional[NumberConfigConfigType] = OMIT,
        ivr_inbound_config: typing.Optional[IvrInboundConfig] = OMIT,
        number: typing.Optional[str] = OMIT,
        text_inbound_config: typing.Optional[TextInboundConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a phone number lease configuration. Use this API endpoint to add an Inbound IVR or Call Tracking feature to a CallFire phone number. Call tracking configuration allows you to track the incoming calls, to analyze and to respond customers using sms or voice replies. For more information see [call tracking page](https://www.callfire.com/products/call-tracking)

        Parameters
        ----------
        number_ : str
            A phone number in E.164 format (11-digit) which needs to be verified. Example: 12132000384

        call_tracking_config : typing.Optional[CallTrackingConfig]

        config_type : typing.Optional[NumberConfigConfigType]
            A type of config. Available values: TRACKING, IVR

        ivr_inbound_config : typing.Optional[IvrInboundConfig]

        number : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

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
        client.numbers.update_number_lease_config(
            number_="number",
        )
        """
        _response = self._raw_client.update_number_lease_config(
            number_,
            call_tracking_config=call_tracking_config,
            config_type=config_type,
            ivr_inbound_config=ivr_inbound_config,
            number=number,
            text_inbound_config=text_inbound_config,
            request_options=request_options,
        )
        return _response.data

    def get_number_lease(
        self,
        number: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberLease:
        """
        Returns a single NumberLease instance for a given number

        Parameters
        ----------
        number : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberLease
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.get_number_lease(
            number="number",
        )
        """
        _response = self._raw_client.get_number_lease(number, fields=fields, request_options=request_options)
        return _response.data

    def update_number_lease(
        self,
        number_: str,
        *,
        auto_renew: typing.Optional[bool] = OMIT,
        call_feature_status: typing.Optional[NumberLeaseCallFeatureStatus] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        lease_begin: typing.Optional[int] = OMIT,
        lease_end: typing.Optional[int] = OMIT,
        national_format: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        region: typing.Optional[Region] = OMIT,
        send_email_on_create: typing.Optional[bool] = OMIT,
        status: typing.Optional[NumberLeaseStatus] = OMIT,
        text_feature_status: typing.Optional[NumberLeaseTextFeatureStatus] = OMIT,
        toll_free: typing.Optional[bool] = OMIT,
        type: typing.Optional[NumberLeaseType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a number lease instance. Ability to turn on/off autoRenew and toggle call/text features for a particular number

        Parameters
        ----------
        number_ : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        auto_renew : typing.Optional[bool]
            Enables the auto renewal of number lease at end of each billing cycle

        call_feature_status : typing.Optional[NumberLeaseCallFeatureStatus]
            A status of a call feature. Available values: DISABLED, ENABLED

        labels : typing.Optional[typing.Sequence[str]]
            ~

        lease_begin : typing.Optional[int]
            A date and time of a lease start. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        lease_end : typing.Optional[int]
            A data and time of a lease finish. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        national_format : typing.Optional[str]
            Formatted number with a country code

        number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384

        region : typing.Optional[Region]

        send_email_on_create : typing.Optional[bool]
            ~

        status : typing.Optional[NumberLeaseStatus]
            A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE

        text_feature_status : typing.Optional[NumberLeaseTextFeatureStatus]
            A status of a text feature. Available values: DISABLED, ENABLED

        toll_free : typing.Optional[bool]
            A  toll-free number

        type : typing.Optional[NumberLeaseType]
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
        client.numbers.update_number_lease(
            number_="number",
        )
        """
        _response = self._raw_client.update_number_lease(
            number_,
            auto_renew=auto_renew,
            call_feature_status=call_feature_status,
            labels=labels,
            lease_begin=lease_begin,
            lease_end=lease_end,
            national_format=national_format,
            number=number,
            region=region,
            send_email_on_create=send_email_on_create,
            status=status,
            text_feature_status=text_feature_status,
            toll_free=toll_free,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def find_numbers_local(
        self,
        *,
        limit: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberList:
        """
        Searches for numbers available for purchase in CallFire local numbers catalog . At least one additional parameter is required. User may filter local numbers by their region information. If all numbers with desirable zip code is already busy search will return available numbers with nearest zip code.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.find_numbers_local()
        """
        _response = self._raw_client.find_numbers_local(
            limit=limit,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def find_number_regions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        city_prefix: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        country: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegionPage:
        """
        Searches for region information. Use this API to obtain detailed region information that can be used to query for more specific phone numbers than a general query.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        city_prefix : typing.Optional[str]
            ~

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        country : typing.Optional[str]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.find_number_regions()
        """
        _response = self._raw_client.find_number_regions(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            city_prefix=city_prefix,
            state=state,
            zipcode=zipcode,
            country=country,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    def find_numbers_tollfree(
        self,
        *,
        pattern: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberList:
        """
        Searches for the toll free numbers which are available for purchase in the CallFire catalog

        Parameters
        ----------
        pattern : typing.Optional[str]
            Filter toll free numbers by prefix, pattern must be 3 char long and should end with '*'. Examples: 8**, 85*, 87* (but 855 will fail because pattern must end with '*').

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberList
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.numbers.find_numbers_tollfree()
        """
        _response = self._raw_client.find_numbers_tollfree(
            pattern=pattern, limit=limit, fields=fields, request_options=request_options
        )
        return _response.data


class AsyncNumbersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNumbersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNumbersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNumbersClient
        """
        return self._raw_client

    async def find_number_leases(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        toll_free: typing.Optional[bool] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberLeasePage:
        """
        Searches for all numbers leased by account user. This API is useful for finding all numbers currently owned by the user. Returns a paged list of number leases.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        label_name : typing.Optional[str]
            A label name

        toll_free : typing.Optional[bool]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberLeasePage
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
            await client.numbers.find_number_leases()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_number_leases(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            label_name=label_name,
            toll_free=toll_free,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def find_number_lease_configs(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        label_name: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberConfigPage:
        """
        Searches for all number lease configs for the user. Returns a paged list of NumberConfig

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        label_name : typing.Optional[str]
            A label name

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberConfigPage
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
            await client.numbers.find_number_lease_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_number_lease_configs(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            label_name=label_name,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def get_number_lease_config(
        self,
        number: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberConfig:
        """
        Returns a single NumberConfig instance for a given number lease

        Parameters
        ----------
        number : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberConfig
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
            await client.numbers.get_number_lease_config(
                number="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_number_lease_config(
            number, fields=fields, request_options=request_options
        )
        return _response.data

    async def update_number_lease_config(
        self,
        number_: str,
        *,
        call_tracking_config: typing.Optional[CallTrackingConfig] = OMIT,
        config_type: typing.Optional[NumberConfigConfigType] = OMIT,
        ivr_inbound_config: typing.Optional[IvrInboundConfig] = OMIT,
        number: typing.Optional[str] = OMIT,
        text_inbound_config: typing.Optional[TextInboundConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a phone number lease configuration. Use this API endpoint to add an Inbound IVR or Call Tracking feature to a CallFire phone number. Call tracking configuration allows you to track the incoming calls, to analyze and to respond customers using sms or voice replies. For more information see [call tracking page](https://www.callfire.com/products/call-tracking)

        Parameters
        ----------
        number_ : str
            A phone number in E.164 format (11-digit) which needs to be verified. Example: 12132000384

        call_tracking_config : typing.Optional[CallTrackingConfig]

        config_type : typing.Optional[NumberConfigConfigType]
            A type of config. Available values: TRACKING, IVR

        ivr_inbound_config : typing.Optional[IvrInboundConfig]

        number : typing.Optional[str]
            Phone number in E.164 format (11-digit). Example: 12132000384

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
            await client.numbers.update_number_lease_config(
                number_="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_number_lease_config(
            number_,
            call_tracking_config=call_tracking_config,
            config_type=config_type,
            ivr_inbound_config=ivr_inbound_config,
            number=number,
            text_inbound_config=text_inbound_config,
            request_options=request_options,
        )
        return _response.data

    async def get_number_lease(
        self,
        number: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberLease:
        """
        Returns a single NumberLease instance for a given number

        Parameters
        ----------
        number : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberLease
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
            await client.numbers.get_number_lease(
                number="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_number_lease(number, fields=fields, request_options=request_options)
        return _response.data

    async def update_number_lease(
        self,
        number_: str,
        *,
        auto_renew: typing.Optional[bool] = OMIT,
        call_feature_status: typing.Optional[NumberLeaseCallFeatureStatus] = OMIT,
        labels: typing.Optional[typing.Sequence[str]] = OMIT,
        lease_begin: typing.Optional[int] = OMIT,
        lease_end: typing.Optional[int] = OMIT,
        national_format: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        region: typing.Optional[Region] = OMIT,
        send_email_on_create: typing.Optional[bool] = OMIT,
        status: typing.Optional[NumberLeaseStatus] = OMIT,
        text_feature_status: typing.Optional[NumberLeaseTextFeatureStatus] = OMIT,
        toll_free: typing.Optional[bool] = OMIT,
        type: typing.Optional[NumberLeaseType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates a number lease instance. Ability to turn on/off autoRenew and toggle call/text features for a particular number

        Parameters
        ----------
        number_ : str
            A phone number in E.164 format (11-digit). Example: 12132000384

        auto_renew : typing.Optional[bool]
            Enables the auto renewal of number lease at end of each billing cycle

        call_feature_status : typing.Optional[NumberLeaseCallFeatureStatus]
            A status of a call feature. Available values: DISABLED, ENABLED

        labels : typing.Optional[typing.Sequence[str]]
            ~

        lease_begin : typing.Optional[int]
            A date and time of a lease start. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        lease_end : typing.Optional[int]
            A data and time of a lease finish. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000

        national_format : typing.Optional[str]
            Formatted number with a country code

        number : typing.Optional[str]
            A phone number in E.164 format (11-digit). Example: 12132000384

        region : typing.Optional[Region]

        send_email_on_create : typing.Optional[bool]
            ~

        status : typing.Optional[NumberLeaseStatus]
            A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE

        text_feature_status : typing.Optional[NumberLeaseTextFeatureStatus]
            A status of a text feature. Available values: DISABLED, ENABLED

        toll_free : typing.Optional[bool]
            A  toll-free number

        type : typing.Optional[NumberLeaseType]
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
            await client.numbers.update_number_lease(
                number_="number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_number_lease(
            number_,
            auto_renew=auto_renew,
            call_feature_status=call_feature_status,
            labels=labels,
            lease_begin=lease_begin,
            lease_end=lease_end,
            national_format=national_format,
            number=number,
            region=region,
            send_email_on_create=send_email_on_create,
            status=status,
            text_feature_status=text_feature_status,
            toll_free=toll_free,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def find_numbers_local(
        self,
        *,
        limit: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberList:
        """
        Searches for numbers available for purchase in CallFire local numbers catalog . At least one additional parameter is required. User may filter local numbers by their region information. If all numbers with desirable zip code is already busy search will return available numbers with nearest zip code.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberList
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
            await client.numbers.find_numbers_local()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_numbers_local(
            limit=limit,
            prefix=prefix,
            city=city,
            state=state,
            zipcode=zipcode,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def find_number_regions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        prefix: typing.Optional[str] = None,
        city: typing.Optional[str] = None,
        city_prefix: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        zipcode: typing.Optional[str] = None,
        country: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegionPage:
        """
        Searches for region information. Use this API to obtain detailed region information that can be used to query for more specific phone numbers than a general query.

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        prefix : typing.Optional[str]
            A 4-7 digit prefix

        city : typing.Optional[str]
            A city name

        city_prefix : typing.Optional[str]
            ~

        state : typing.Optional[str]
            A two-letter state code. Example: CA, IL, etc.

        zipcode : typing.Optional[str]
            A five-digit Zipcode

        country : typing.Optional[str]
            ~

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionPage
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
            await client.numbers.find_number_regions()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_number_regions(
            limit=limit,
            offset=offset,
            prefix=prefix,
            city=city,
            city_prefix=city_prefix,
            state=state,
            zipcode=zipcode,
            country=country,
            fields=fields,
            request_options=request_options,
        )
        return _response.data

    async def find_numbers_tollfree(
        self,
        *,
        pattern: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NumberList:
        """
        Searches for the toll free numbers which are available for purchase in the CallFire catalog

        Parameters
        ----------
        pattern : typing.Optional[str]
            Filter toll free numbers by prefix, pattern must be 3 char long and should end with '*'. Examples: 8**, 85*, 87* (but 855 will fail because pattern must end with '*').

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberList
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
            await client.numbers.find_numbers_tollfree()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_numbers_tollfree(
            pattern=pattern, limit=limit, fields=fields, request_options=request_options
        )
        return _response.data
