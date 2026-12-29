

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_trunk_response import CreateTrunkResponse
from ..types.ipip_trunk_spec import IpipTrunkSpec
from ..types.sip_register_trunk_spec import SipRegisterTrunkSpec
from ..types.trunk_view import TrunkView
from ..types.trunks_list_response import TrunksListResponse
from .raw_client import AsyncRawSipTrunksClient, RawSipTrunksClient
from .types.create_trunk_request_type import CreateTrunkRequestType


OMIT = typing.cast(typing.Any, ...)


class SipTrunksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSipTrunksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSipTrunksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSipTrunksClient
        """
        return self._raw_client

    def list_sip_trunks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrunksListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrunksListResponse
            List of trunks

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_trunks.list_sip_trunks()
        """
        _response = self._raw_client.list_sip_trunks(request_options=request_options)
        return _response.data

    def create_sip_trunk(
        self,
        *,
        type: CreateTrunkRequestType,
        app_id: typing.Optional[str] = OMIT,
        sip_register: typing.Optional[SipRegisterTrunkSpec] = OMIT,
        ip_ip: typing.Optional[IpipTrunkSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTrunkResponse:
        """
        Creates a typed SIP trunk. For `type: "sip_register"`, VoiceBlender begins REGISTERing to the supplied registrar URI with digest auth, refreshes before expiry, and routes inbound INVITEs that arrive on that peer's socket plus outbound INVITEs whose `from` matches the AOR through the trunk. Set `sip_register.outbound_proxy` to send both the REGISTER and those INVITEs via a next-hop proxy instead of straight at the registrar; the Request-URI and digest authentication still target `registrar_uri`. It defaults to `SIP_OUTBOUND_PROXY` and is resolved at creation time, so the trunk snapshot reports the hop actually in effect. For `type: "ip_ip"`, returns 501 (reserved, not yet implemented).

        Parameters
        ----------
        type : CreateTrunkRequestType
            Trunk type discriminator. Only `sip_register` is implemented today; `ip_ip` is reserved and returns 501.

        app_id : typing.Optional[str]
            Application identifier carried through to every event emitted by this trunk.

        sip_register : typing.Optional[SipRegisterTrunkSpec]
            Required when type == "sip_register". Configures the outbound REGISTER (registrar URI, AOR, digest credentials, expiry).

        ip_ip : typing.Optional[IpipTrunkSpec]
            Reserved for static-IP peering (no REGISTER). Not yet implemented; supplying this returns 501.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTrunkResponse
            Trunk accepted; REGISTER runs asynchronously

        Examples
        --------
        from fern.sip_trunks import CreateTrunkRequestType

        from fern import FernApi

        client = FernApi()
        client.sip_trunks.create_sip_trunk(
            type=CreateTrunkRequestType.SIP_REGISTER,
        )
        """
        _response = self._raw_client.create_sip_trunk(
            type=type, app_id=app_id, sip_register=sip_register, ip_ip=ip_ip, request_options=request_options
        )
        return _response.data

    def get_sip_trunk(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TrunkView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrunkView
            Trunk view

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_trunks.get_sip_trunk(
            id="id",
        )
        """
        _response = self._raw_client.get_sip_trunk(id, request_options=request_options)
        return _response.data

    def delete_sip_trunk(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns 202 Accepted; the unregister (REGISTER with Expires: 0) and final removal run asynchronously.

        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_trunks.delete_sip_trunk(
            id="id",
        )
        """
        _response = self._raw_client.delete_sip_trunk(id, request_options=request_options)
        return _response.data


class AsyncSipTrunksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSipTrunksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSipTrunksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSipTrunksClient
        """
        return self._raw_client

    async def list_sip_trunks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TrunksListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrunksListResponse
            List of trunks

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_trunks.list_sip_trunks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sip_trunks(request_options=request_options)
        return _response.data

    async def create_sip_trunk(
        self,
        *,
        type: CreateTrunkRequestType,
        app_id: typing.Optional[str] = OMIT,
        sip_register: typing.Optional[SipRegisterTrunkSpec] = OMIT,
        ip_ip: typing.Optional[IpipTrunkSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTrunkResponse:
        """
        Creates a typed SIP trunk. For `type: "sip_register"`, VoiceBlender begins REGISTERing to the supplied registrar URI with digest auth, refreshes before expiry, and routes inbound INVITEs that arrive on that peer's socket plus outbound INVITEs whose `from` matches the AOR through the trunk. Set `sip_register.outbound_proxy` to send both the REGISTER and those INVITEs via a next-hop proxy instead of straight at the registrar; the Request-URI and digest authentication still target `registrar_uri`. It defaults to `SIP_OUTBOUND_PROXY` and is resolved at creation time, so the trunk snapshot reports the hop actually in effect. For `type: "ip_ip"`, returns 501 (reserved, not yet implemented).

        Parameters
        ----------
        type : CreateTrunkRequestType
            Trunk type discriminator. Only `sip_register` is implemented today; `ip_ip` is reserved and returns 501.

        app_id : typing.Optional[str]
            Application identifier carried through to every event emitted by this trunk.

        sip_register : typing.Optional[SipRegisterTrunkSpec]
            Required when type == "sip_register". Configures the outbound REGISTER (registrar URI, AOR, digest credentials, expiry).

        ip_ip : typing.Optional[IpipTrunkSpec]
            Reserved for static-IP peering (no REGISTER). Not yet implemented; supplying this returns 501.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTrunkResponse
            Trunk accepted; REGISTER runs asynchronously

        Examples
        --------
        import asyncio

        from fern.sip_trunks import CreateTrunkRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_trunks.create_sip_trunk(
                type=CreateTrunkRequestType.SIP_REGISTER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_sip_trunk(
            type=type, app_id=app_id, sip_register=sip_register, ip_ip=ip_ip, request_options=request_options
        )
        return _response.data

    async def get_sip_trunk(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TrunkView:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrunkView
            Trunk view

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_trunks.get_sip_trunk(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_sip_trunk(id, request_options=request_options)
        return _response.data

    async def delete_sip_trunk(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns 202 Accepted; the unregister (REGISTER with Expires: 0) and final removal run asynchronously.

        Parameters
        ----------
        id : str
            Leg ID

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
            await client.sip_trunks.delete_sip_trunk(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_sip_trunk(id, request_options=request_options)
        return _response.data
