

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.account_light_list import AccountLightList
from ..types.alias_detail import AliasDetail
from ..types.alias_list import AliasList
from ..types.basic_result import BasicResult
from ..types.id_result import IdResult
from .raw_client import AsyncRawAliasClient, RawAliasClient


OMIT = typing.cast(typing.Any, ...)


class AliasClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAliasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAliasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAliasClient
        """
        return self._raw_client

    def sec_alias_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AliasList:
        """
        Lists all aliases of the current user.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AliasList
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_get()
        """
        _response = self._raw_client.sec_alias_get(q=q, request_options=request_options)
        return _response.data

    def sec_alias_post(
        self,
        *,
        name: str,
        validity: int,
        enabled: bool,
        members: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Create a new alias. The id is generated to some random string
        if not specified, such that the URLs resulting from this alias
        are not guessable.

        Parameters
        ----------
        name : str

        validity : int

        enabled : bool

        members : typing.Sequence[str]

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_post(
            name="name",
            validity=1,
            enabled=True,
            members=["members"],
        )
        """
        _response = self._raw_client.sec_alias_post(
            name=name, validity=validity, enabled=enabled, members=members, id=id, request_options=request_options
        )
        return _response.data

    def sec_alias_id_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AliasDetail:
        """
        Returns details about an alias for the given id.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AliasDetail
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_id_get(
            id="id",
        )
        """
        _response = self._raw_client.sec_alias_id_get(id, request_options=request_options)
        return _response.data

    def sec_alias_id_post(
        self,
        id_: str,
        *,
        name: str,
        validity: int,
        enabled: bool,
        members: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Change some properties of an existing alias.

        The id is optional; if it is not specified a new random one
        will be generated.

        Parameters
        ----------
        id_ : str
            A share identifier

        name : str

        validity : int

        enabled : bool

        members : typing.Sequence[str]

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_id_post(
            id_="id",
            name="name",
            validity=1,
            enabled=True,
            members=["members"],
        )
        """
        _response = self._raw_client.sec_alias_id_post(
            id_, name=name, validity=validity, enabled=enabled, members=members, id=id, request_options=request_options
        )
        return _response.data

    def sec_alias_id_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> BasicResult:
        """
        Deletes an alias.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_id_delete(
            id="id",
        )
        """
        _response = self._raw_client.sec_alias_id_delete(id, request_options=request_options)
        return _response.data

    def sec_alias_member_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountLightList:
        """
        Gets a list of accounts suitable for adding them as members to
        an alias.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountLightList
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.alias.sec_alias_member_get()
        """
        _response = self._raw_client.sec_alias_member_get(q=q, request_options=request_options)
        return _response.data


class AsyncAliasClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAliasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAliasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAliasClient
        """
        return self._raw_client

    async def sec_alias_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AliasList:
        """
        Lists all aliases of the current user.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AliasList
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_get(q=q, request_options=request_options)
        return _response.data

    async def sec_alias_post(
        self,
        *,
        name: str,
        validity: int,
        enabled: bool,
        members: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Create a new alias. The id is generated to some random string
        if not specified, such that the URLs resulting from this alias
        are not guessable.

        Parameters
        ----------
        name : str

        validity : int

        enabled : bool

        members : typing.Sequence[str]

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_post(
                name="name",
                validity=1,
                enabled=True,
                members=["members"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_post(
            name=name, validity=validity, enabled=enabled, members=members, id=id, request_options=request_options
        )
        return _response.data

    async def sec_alias_id_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AliasDetail:
        """
        Returns details about an alias for the given id.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AliasDetail
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_id_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_id_get(id, request_options=request_options)
        return _response.data

    async def sec_alias_id_post(
        self,
        id_: str,
        *,
        name: str,
        validity: int,
        enabled: bool,
        members: typing.Sequence[str],
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Change some properties of an existing alias.

        The id is optional; if it is not specified a new random one
        will be generated.

        Parameters
        ----------
        id_ : str
            A share identifier

        name : str

        validity : int

        enabled : bool

        members : typing.Sequence[str]

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_id_post(
                id_="id",
                name="name",
                validity=1,
                enabled=True,
                members=["members"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_id_post(
            id_, name=name, validity=validity, enabled=enabled, members=members, id=id, request_options=request_options
        )
        return _response.data

    async def sec_alias_id_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Deletes an alias.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_id_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_id_delete(id, request_options=request_options)
        return _response.data

    async def sec_alias_member_get(
        self, *, q: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountLightList:
        """
        Gets a list of accounts suitable for adding them as members to
        an alias.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountLightList
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alias.sec_alias_member_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_alias_member_get(q=q, request_options=request_options)
        return _response.data
