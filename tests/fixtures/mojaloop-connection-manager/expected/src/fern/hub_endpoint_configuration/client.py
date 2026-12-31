

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_endpoint_direction import BaseEndpointDirection
from ..types.base_endpoint_state import BaseEndpointState
from ..types.base_endpoint_type import BaseEndpointType
from ..types.end_point_any import EndPointAny
from ..types.end_point_any_value import EndPointAnyValue
from ..types.end_point_ip import EndPointIp
from ..types.end_point_url import EndPointUrl
from ..types.ip_entry import IpEntry
from ..types.url_entry import UrlEntry
from .raw_client import AsyncRawHubEndpointConfigurationClient, RawHubEndpointConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class HubEndpointConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHubEndpointConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHubEndpointConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHubEndpointConfigurationClient
        """
        return self._raw_client

    def get_hub_endpoints(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[EndPointAny]:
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
        client.hub_endpoint_configuration.get_hub_endpoints()
        """
        _response = self._raw_client.get_hub_endpoints(request_options=request_options)
        return _response.data

    def get_hub_ingress_ips(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_ingress_ips()
        """
        _response = self._raw_client.get_hub_ingress_ips(request_options=request_options)
        return _response.data

    def create_hub_ingress_ip(
        self, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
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
        client.hub_endpoint_configuration.create_hub_ingress_ip(
            value=IpEntry(),
        )
        """
        _response = self._raw_client.create_hub_ingress_ip(value=value, request_options=request_options)
        return _response.data

    def get_hub_ingress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_ingress_ip_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_hub_ingress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    def update_hub_ingress_ip_endpoint(
        self, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.update_hub_ingress_ip_endpoint(
            ep_id="epId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.update_hub_ingress_ip_endpoint(ep_id, value=value, request_options=request_options)
        return _response.data

    def delete_hub_ingress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.delete_hub_ingress_ip_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_hub_ingress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    def get_hub_ingress_urls(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointUrl]:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_ingress_urls()
        """
        _response = self._raw_client.get_hub_ingress_urls(request_options=request_options)
        return _response.data

    def create_hub_ingress_url(
        self, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointUrl:
        """
        Adds a Hub ingress URL with state NEW

        Parameters
        ----------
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
        client.hub_endpoint_configuration.create_hub_ingress_url(
            value=UrlEntry(),
        )
        """
        _response = self._raw_client.create_hub_ingress_url(value=value, request_options=request_options)
        return _response.data

    def get_hub_ingress_url_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_ingress_url_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_hub_ingress_url_endpoint(ep_id, request_options=request_options)
        return _response.data

    def update_hub_ingress_url_endpoint(
        self, ep_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.update_hub_ingress_url_endpoint(
            ep_id="epId",
            value=UrlEntry(),
        )
        """
        _response = self._raw_client.update_hub_ingress_url_endpoint(
            ep_id, value=value, request_options=request_options
        )
        return _response.data

    def delete_hub_ingress_url_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.delete_hub_ingress_url_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_hub_ingress_url_endpoint(ep_id, request_options=request_options)
        return _response.data

    def get_hub_egress_ips(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_egress_ips()
        """
        _response = self._raw_client.get_hub_egress_ips(request_options=request_options)
        return _response.data

    def create_hub_egress_ip(
        self, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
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
        client.hub_endpoint_configuration.create_hub_egress_ip(
            value=IpEntry(),
        )
        """
        _response = self._raw_client.create_hub_egress_ip(value=value, request_options=request_options)
        return _response.data

    def get_hub_egress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_egress_ip_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_hub_egress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    def update_hub_egress_ip_endpoint(
        self, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.update_hub_egress_ip_endpoint(
            ep_id="epId",
            value=IpEntry(),
        )
        """
        _response = self._raw_client.update_hub_egress_ip_endpoint(ep_id, value=value, request_options=request_options)
        return _response.data

    def delete_hub_egress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.delete_hub_egress_ip_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_hub_egress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    def get_hub_endpoint(self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> EndPointAny:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.get_hub_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.get_hub_endpoint(ep_id, request_options=request_options)
        return _response.data

    def update_hub_endpoint(
        self,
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
        client.hub_endpoint_configuration.update_hub_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.update_hub_endpoint(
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

    def delete_hub_endpoint(self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.hub_endpoint_configuration.delete_hub_endpoint(
            ep_id="epId",
        )
        """
        _response = self._raw_client.delete_hub_endpoint(ep_id, request_options=request_options)
        return _response.data


class AsyncHubEndpointConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHubEndpointConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHubEndpointConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHubEndpointConfigurationClient
        """
        return self._raw_client

    async def get_hub_endpoints(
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
            await client.hub_endpoint_configuration.get_hub_endpoints()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_endpoints(request_options=request_options)
        return _response.data

    async def get_hub_ingress_ips(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_ingress_ips()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_ingress_ips(request_options=request_options)
        return _response.data

    async def create_hub_ingress_ip(
        self, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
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
            await client.hub_endpoint_configuration.create_hub_ingress_ip(
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_hub_ingress_ip(value=value, request_options=request_options)
        return _response.data

    async def get_hub_ingress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_ingress_ip_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_ingress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def update_hub_ingress_ip_endpoint(
        self, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.update_hub_ingress_ip_endpoint(
                ep_id="epId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_hub_ingress_ip_endpoint(
            ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_hub_ingress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.delete_hub_ingress_ip_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_ingress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def get_hub_ingress_urls(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointUrl]:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_ingress_urls()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_ingress_urls(request_options=request_options)
        return _response.data

    async def create_hub_ingress_url(
        self, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointUrl:
        """
        Adds a Hub ingress URL with state NEW

        Parameters
        ----------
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
            await client.hub_endpoint_configuration.create_hub_ingress_url(
                value=UrlEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_hub_ingress_url(value=value, request_options=request_options)
        return _response.data

    async def get_hub_ingress_url_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_ingress_url_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_ingress_url_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def update_hub_ingress_url_endpoint(
        self, ep_id: str, *, value: UrlEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.update_hub_ingress_url_endpoint(
                ep_id="epId",
                value=UrlEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_hub_ingress_url_endpoint(
            ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_hub_ingress_url_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.delete_hub_ingress_url_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_ingress_url_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def get_hub_egress_ips(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EndPointIp]:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_egress_ips()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_egress_ips(request_options=request_options)
        return _response.data

    async def create_hub_egress_ip(
        self, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointIp:
        """
        Adds the entry with state NEW

        Parameters
        ----------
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
            await client.hub_endpoint_configuration.create_hub_egress_ip(
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_hub_egress_ip(value=value, request_options=request_options)
        return _response.data

    async def get_hub_egress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_egress_ip_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_egress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def update_hub_egress_ip_endpoint(
        self, ep_id: str, *, value: IpEntry, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.update_hub_egress_ip_endpoint(
                ep_id="epId",
                value=IpEntry(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_hub_egress_ip_endpoint(
            ep_id, value=value, request_options=request_options
        )
        return _response.data

    async def delete_hub_egress_ip_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.delete_hub_egress_ip_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_egress_ip_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def get_hub_endpoint(
        self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndPointAny:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.get_hub_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_endpoint(ep_id, request_options=request_options)
        return _response.data

    async def update_hub_endpoint(
        self,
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
            await client.hub_endpoint_configuration.update_hub_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_hub_endpoint(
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

    async def delete_hub_endpoint(self, ep_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.hub_endpoint_configuration.delete_hub_endpoint(
                ep_id="epId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_endpoint(ep_id, request_options=request_options)
        return _response.data
