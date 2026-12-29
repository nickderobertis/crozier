

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cont1a_cont2a import Cont1ACont2A
from ..types.cont1a_cont2a_leaf2e import Cont1ACont2ALeaf2E
from .raw_client import AsyncRawCont1AClient, RawCont1AClient


OMIT = typing.cast(typing.Any, ...)


class Cont1AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCont1AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCont1AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCont1AClient
        """
        return self._raw_client

    def get_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1ACont2A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1ACont2A
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a.get_cont1a_cont2a(
            target="target",
        )
        """
        _response = self._raw_client.get_cont1a_cont2a(target, request_options=request_options)
        return _response.data

    def post_cont1a_cont2a(
        self,
        target: str,
        *,
        leaf2b: int,
        leaf2a: typing.Optional[int] = OMIT,
        leaf2c: typing.Optional[str] = OMIT,
        leaf2d: typing.Optional[int] = OMIT,
        leaf2e: typing.Optional[Cont1ACont2ALeaf2E] = OMIT,
        leaf2f: typing.Optional[str] = OMIT,
        leaf2g: typing.Optional[bool] = OMIT,
        leaf2h: typing.Optional[str] = OMIT,
        leaf2i: typing.Optional[dt.datetime] = OMIT,
        leaf2j: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        leaf2b : int
            Voltage leaf inside Container 2a

        leaf2a : typing.Optional[int]
            Numeric leaf inside Container 2a

        leaf2c : typing.Optional[str]
            Read only leaf inside Container 2a

        leaf2d : typing.Optional[int]
            Another integer inside Container 2a

        leaf2e : typing.Optional[Cont1ACont2ALeaf2E]

        leaf2f : typing.Optional[str]
            binary leaf inside container 2a

        leaf2g : typing.Optional[bool]
            Boolean leaf inside Container 2a

        leaf2h : typing.Optional[str]
            UUID leaf inside Container 2a

        leaf2i : typing.Optional[dt.datetime]
            Date and Time leaf inside Container 2a

        leaf2j : typing.Optional[str]
            yang-identifier leaf inside Container 2a

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a.post_cont1a_cont2a(
            target="target",
            leaf2b=1,
        )
        """
        _response = self._raw_client.post_cont1a_cont2a(
            target,
            leaf2b=leaf2b,
            leaf2a=leaf2a,
            leaf2c=leaf2c,
            leaf2d=leaf2d,
            leaf2e=leaf2e,
            leaf2f=leaf2f,
            leaf2g=leaf2g,
            leaf2h=leaf2h,
            leaf2i=leaf2i,
            leaf2j=leaf2j,
            request_options=request_options,
        )
        return _response.data

    def delete_cont1a_cont2a(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cont1a.delete_cont1a_cont2a(
            target="target",
        )
        """
        _response = self._raw_client.delete_cont1a_cont2a(target, request_options=request_options)
        return _response.data


class AsyncCont1AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCont1AClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCont1AClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCont1AClient
        """
        return self._raw_client

    async def get_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Cont1ACont2A:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cont1ACont2A
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a.get_cont1a_cont2a(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cont1a_cont2a(target, request_options=request_options)
        return _response.data

    async def post_cont1a_cont2a(
        self,
        target: str,
        *,
        leaf2b: int,
        leaf2a: typing.Optional[int] = OMIT,
        leaf2c: typing.Optional[str] = OMIT,
        leaf2d: typing.Optional[int] = OMIT,
        leaf2e: typing.Optional[Cont1ACont2ALeaf2E] = OMIT,
        leaf2f: typing.Optional[str] = OMIT,
        leaf2g: typing.Optional[bool] = OMIT,
        leaf2h: typing.Optional[str] = OMIT,
        leaf2i: typing.Optional[dt.datetime] = OMIT,
        leaf2j: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        leaf2b : int
            Voltage leaf inside Container 2a

        leaf2a : typing.Optional[int]
            Numeric leaf inside Container 2a

        leaf2c : typing.Optional[str]
            Read only leaf inside Container 2a

        leaf2d : typing.Optional[int]
            Another integer inside Container 2a

        leaf2e : typing.Optional[Cont1ACont2ALeaf2E]

        leaf2f : typing.Optional[str]
            binary leaf inside container 2a

        leaf2g : typing.Optional[bool]
            Boolean leaf inside Container 2a

        leaf2h : typing.Optional[str]
            UUID leaf inside Container 2a

        leaf2i : typing.Optional[dt.datetime]
            Date and Time leaf inside Container 2a

        leaf2j : typing.Optional[str]
            yang-identifier leaf inside Container 2a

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a.post_cont1a_cont2a(
                target="target",
                leaf2b=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cont1a_cont2a(
            target,
            leaf2b=leaf2b,
            leaf2a=leaf2a,
            leaf2c=leaf2c,
            leaf2d=leaf2d,
            leaf2e=leaf2e,
            leaf2f=leaf2f,
            leaf2g=leaf2g,
            leaf2h=leaf2h,
            leaf2i=leaf2i,
            leaf2j=leaf2j,
            request_options=request_options,
        )
        return _response.data

    async def delete_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cont1a.delete_cont1a_cont2a(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cont1a_cont2a(target, request_options=request_options)
        return _response.data
