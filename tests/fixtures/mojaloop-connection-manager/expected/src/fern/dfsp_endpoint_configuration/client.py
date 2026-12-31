

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_endpoint_direction import BaseEndpointDirection
from ..types.base_endpoint_state import BaseEndpointState
from ..types.base_endpoint_type import BaseEndpointType
from ..types.create_dfsp_egress_res import CreateDfspEgressRes
from ..types.create_dfsp_ingress_res import CreateDfspIngressRes
from ..types.end_point_any import EndPointAny
from ..types.end_point_any_value import EndPointAnyValue
from ..types.end_point_ip import EndPointIp
from ..types.end_point_url import EndPointUrl
from ..types.get_dfsp_egress_res import GetDfspEgressRes
from ..types.get_dfsp_ingress_res import GetDfspIngressRes
from ..types.ip_entry import IpEntry
from ..types.url_entry import UrlEntry
from .raw_client import AsyncRawDfspEndpointConfigurationClient, RawDfspEndpointConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class DfspEndpointConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDfspEndpointConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDfspEndpointConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDfspEndpointConfigurationClient
        """
        return self._raw_client

    def get_unprocessed_endpoint_items(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_unprocessed_endpoint_items()
        """
        _response = self._raw_client.get_unprocessed_endpoint_items(request_options=request_options)
        return _response.data

    def get_dfsp_endpoints(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_endpoints(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_endpoints(dfsp_id, request_options=request_options)
        return _response.data

    def get_unprocessed_dfsp_items(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_unprocessed_dfsp_items(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_unprocessed_dfsp_items(dfsp_id, request_options=request_options)
        return _response.data

    def get_dfsp_ingress(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDfspIngressRes:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDfspIngressRes
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_ingress(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_ingress(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_ingress(
        self, dfsp_id: str, *, url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateDfspIngressRes:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        url : typing.Optional[str]
            URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDfspIngressRes
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.create_dfsp_ingress(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.create_dfsp_ingress(dfsp_id, url=url, request_options=request_options)
        return _response.data

    def get_dfsp_ingress_ips(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointIp]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_ingress_ips(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_ingress_ips(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_ingress_ip(
        self, dfsp_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointIp
            successful operation

        Examples
        --------
        from fern import FernApi, IpEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.create_dfsp_ingress_ip(
            dfsp_id="dfspId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.create_dfsp_ingress_ip(dfsp_id, value=value, request_options=request_options)
        return _response.data

    def get_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_ingress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_dfsp_ingress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def update_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi, IpEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.update_dfsp_ingress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.update_dfsp_ingress_ip_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    def delete_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
        client.dfsp_endpoint_configuration.delete_dfsp_ingress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_dfsp_ingress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def get_dfsp_ingress_urls(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointUrl]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointUrl]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_ingress_urls(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_ingress_urls(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_ingress_url(
        self, dfsp_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointUrl:
        """
        Adds a DFSP ingress URL with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : UrlEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointUrl
            successful operation

        Examples
        --------
        from fern import FernApi, UrlEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.create_dfsp_ingress_url(
            dfsp_id="dfspId",
            value=UrlEntry(),
        )
        """
        _response = self._raw_client.create_dfsp_ingress_url(dfsp_id, value=value, request_options=request_options)
        return _response.data

    def get_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_ingress_url_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_dfsp_ingress_url_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def update_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : UrlEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi, UrlEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.update_dfsp_ingress_url_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
            value=UrlEntry(),
        )
        """
        _response = self._raw_client.update_dfsp_ingress_url_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    def delete_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
        client.dfsp_endpoint_configuration.delete_dfsp_ingress_url_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_dfsp_ingress_url_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def get_dfsp_egress(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDfspEgressRes:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDfspEgressRes
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_egress(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_egress(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_egress(
        self,
        dfsp_id: str,
        *,
        ip_list: typing.Optional[typing.Sequence[IpEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateDfspEgressRes:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ip_list : typing.Optional[typing.Sequence[IpEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDfspEgressRes
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.create_dfsp_egress(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.create_dfsp_egress(dfsp_id, ip_list=ip_list, request_options=request_options)
        return _response.data

    def get_dfsp_egress_ips(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointIp]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_egress_ips(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_egress_ips(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_egress_ip(
        self, dfsp_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointIp
            successful operation

        Examples
        --------
        from fern import FernApi, IpEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.create_dfsp_egress_ip(
            dfsp_id="dfspId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.create_dfsp_egress_ip(dfsp_id, value=value, request_options=request_options)
        return _response.data

    def get_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_egress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_dfsp_egress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def update_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi, IpEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.update_dfsp_egress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.update_dfsp_egress_ip_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    def delete_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
        client.dfsp_endpoint_configuration.delete_dfsp_egress_ip_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_dfsp_egress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def get_dfsp_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.get_dfsp_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_dfsp_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def update_dfsp_endpoint(
        self,
        dfsp_id_: str,
        ep_id: str,
        *,
        value: typing.Optional[EndPointAnyValue] = OMIT,
        id: typing.Optional[int] = OMIT,
        type: typing.Optional[BaseEndpointType] = OMIT,
        direction: typing.Optional[BaseEndpointDirection] = OMIT,
        state: typing.Optional[BaseEndpointState] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        dfsp_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id_ : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : typing.Optional[EndPointAnyValue]
            It's *either* {url} OR {address and ports}.

        id : typing.Optional[int]

        type : typing.Optional[BaseEndpointType]

        direction : typing.Optional[BaseEndpointDirection]

        state : typing.Optional[BaseEndpointState]

        created_date : typing.Optional[dt.datetime]

        created_by : typing.Optional[str]

        dfsp_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.update_dfsp_endpoint(
            dfsp_id_="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.update_dfsp_endpoint(
            dfsp_id_,
            ep_id,
            value=value,
            id=id,
            type=type,
            direction=direction,
            state=state,
            created_date=created_date,
            created_by=created_by,
            dfsp_id=dfsp_id,
            request_options=request_options,
        )
        return _response.data

    def delete_dfsp_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
        client.dfsp_endpoint_configuration.delete_dfsp_endpoint(
            dfsp_id="dfspId",
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_dfsp_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    def confirm_endpoint_item(
        self, dfsp_id: str, ep_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : float
            ID of the endpoint item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_endpoint_configuration.confirm_endpoint_item(
            dfsp_id="dfspId",
            ep_id=1.1,
        )
        """
        _response = self._raw_client.confirm_endpoint_item(dfsp_id, ep_id, request_options=request_options)
        return _response.data


class AsyncDfspEndpointConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDfspEndpointConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDfspEndpointConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDfspEndpointConfigurationClient
        """
        return self._raw_client

    async def get_unprocessed_endpoint_items(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_unprocessed_endpoint_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unprocessed_endpoint_items(request_options=request_options)
        return _response.data

    async def get_dfsp_endpoints(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_endpoints(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_endpoints(dfsp_id, request_options=request_options)
        return _response.data

    async def get_unprocessed_dfsp_items(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointAny]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointAny]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_unprocessed_dfsp_items(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unprocessed_dfsp_items(dfsp_id, request_options=request_options)
        return _response.data

    async def get_dfsp_ingress(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDfspIngressRes:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDfspIngressRes
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_ingress(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_ingress(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_ingress(
        self, dfsp_id: str, *, url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateDfspIngressRes:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        url : typing.Optional[str]
            URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDfspIngressRes
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.create_dfsp_ingress(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_ingress(dfsp_id, url=url, request_options=request_options)
        return _response.data

    async def get_dfsp_ingress_ips(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointIp]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_ingress_ips(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_ingress_ips(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_ingress_ip(
        self, dfsp_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointIp
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IpEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.create_dfsp_ingress_ip(
                dfsp_id="dfspId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_ingress_ip(dfsp_id, value=value, request_options=request_options)
        return _response.data

    async def get_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_ingress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_ingress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    async def update_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IpEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.update_dfsp_ingress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp_ingress_ip_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_dfsp_ingress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
            await client.dfsp_endpoint_configuration.delete_dfsp_ingress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_ingress_ip_endpoint(
            dfsp_id, ep_id, request_options=request_options
        )
        return _response.data

    async def get_dfsp_ingress_urls(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointUrl]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointUrl]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_ingress_urls(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_ingress_urls(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_ingress_url(
        self, dfsp_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointUrl:
        """
        Adds a DFSP ingress URL with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : UrlEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointUrl
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UrlEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.create_dfsp_ingress_url(
                dfsp_id="dfspId",
                value=UrlEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_ingress_url(
            dfsp_id, value=value, request_options=request_options
        )
        return _response.data

    async def get_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_ingress_url_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_ingress_url_endpoint(
            dfsp_id, ep_id, request_options=request_options
        )
        return _response.data

    async def update_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : UrlEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UrlEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.update_dfsp_ingress_url_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
                value=UrlEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp_ingress_url_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_dfsp_ingress_url_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
            await client.dfsp_endpoint_configuration.delete_dfsp_ingress_url_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_ingress_url_endpoint(
            dfsp_id, ep_id, request_options=request_options
        )
        return _response.data

    async def get_dfsp_egress(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDfspEgressRes:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDfspEgressRes
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_egress(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_egress(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_egress(
        self,
        dfsp_id: str,
        *,
        ip_list: typing.Optional[typing.Sequence[IpEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateDfspEgressRes:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ip_list : typing.Optional[typing.Sequence[IpEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateDfspEgressRes
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.create_dfsp_egress(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_egress(dfsp_id, ip_list=ip_list, request_options=request_options)
        return _response.data

    async def get_dfsp_egress_ips(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EndPointIp]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_egress_ips(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_egress_ips(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_egress_ip(
        self, dfsp_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointIp
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IpEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.create_dfsp_egress_ip(
                dfsp_id="dfspId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_egress_ip(dfsp_id, value=value, request_options=request_options)
        return _response.data

    async def get_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_egress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_egress_ip_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    async def update_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : IpEntry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IpEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.update_dfsp_egress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp_egress_ip_endpoint(
            dfsp_id, ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_dfsp_egress_ip_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
            await client.dfsp_endpoint_configuration.delete_dfsp_egress_ip_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_egress_ip_endpoint(
            dfsp_id, ep_id, request_options=request_options
        )
        return _response.data

    async def get_dfsp_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.get_dfsp_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    async def update_dfsp_endpoint(
        self,
        dfsp_id_: str,
        ep_id: str,
        *,
        value: typing.Optional[EndPointAnyValue] = OMIT,
        id: typing.Optional[int] = OMIT,
        type: typing.Optional[BaseEndpointType] = OMIT,
        direction: typing.Optional[BaseEndpointDirection] = OMIT,
        state: typing.Optional[BaseEndpointState] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        dfsp_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id_ : str
            DFSP id

        ep_id : str
            Endpoint entry id

        value : typing.Optional[EndPointAnyValue]
            It's *either* {url} OR {address and ports}.

        id : typing.Optional[int]

        type : typing.Optional[BaseEndpointType]

        direction : typing.Optional[BaseEndpointDirection]

        state : typing.Optional[BaseEndpointState]

        created_date : typing.Optional[dt.datetime]

        created_by : typing.Optional[str]

        dfsp_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.update_dfsp_endpoint(
                dfsp_id_="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp_endpoint(
            dfsp_id_,
            ep_id,
            value=value,
            id=id,
            type=type,
            direction=direction,
            state=state,
            created_date=created_date,
            created_by=created_by,
            dfsp_id=dfsp_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_dfsp_endpoint(
        self, dfsp_id: str, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : str
            Endpoint entry id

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
            await client.dfsp_endpoint_configuration.delete_dfsp_endpoint(
                dfsp_id="dfspId",
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_endpoint(dfsp_id, ep_id, request_options=request_options)
        return _response.data

    async def confirm_endpoint_item(
        self, dfsp_id: str, ep_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        ep_id : float
            ID of the endpoint item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndPointAny
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_endpoint_configuration.confirm_endpoint_item(
                dfsp_id="dfspId",
                ep_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.confirm_endpoint_item(dfsp_id, ep_id, request_options=request_options)
        return _response.data
