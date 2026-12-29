

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.affiliation import Affiliation
from ..types.affiliation_member import AffiliationMember
from ..types.paginated_affiliation_response import PaginatedAffiliationResponse
from ..types.upload_sigil_response import UploadSigilResponse
from .raw_client import AsyncRawAffiliationsClient, RawAffiliationsClient


OMIT = typing.cast(typing.Any, ...)


class AffiliationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAffiliationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAffiliationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAffiliationsClient
        """
        return self._raw_client

    def list_affiliation_members(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AffiliationMember]:
        """
        Parameters
        ----------
        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AffiliationMember]
            List of affiliation members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.list_affiliation_members(
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.list_affiliation_members(affiliation_id, request_options=request_options)
        return _response.data

    def add_affiliation_member(
        self, affiliation_id: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Updated affiliation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.add_affiliation_member(
            affiliation_id="affiliationId",
            alter_id="alterId",
        )
        """
        _response = self._raw_client.add_affiliation_member(
            affiliation_id, alter_id=alter_id, request_options=request_options
        )
        return _response.data

    def remove_affiliation_member(
        self, affiliation_id: str, member_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

        member_id : str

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
        client.affiliations.remove_affiliation_member(
            affiliation_id="affiliationId",
            member_id="memberId",
        )
        """
        _response = self._raw_client.remove_affiliation_member(
            affiliation_id, member_id, request_options=request_options
        )
        return _response.data

    def update_affiliation_member(
        self,
        affiliation_id: str,
        member_id: str,
        *,
        is_leader: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliationMember:
        """
        Parameters
        ----------
        affiliation_id : str

        member_id : str

        is_leader : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliationMember
            Updated member

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.update_affiliation_member(
            affiliation_id="affiliationId",
            member_id="memberId",
        )
        """
        _response = self._raw_client.update_affiliation_member(
            affiliation_id, member_id, is_leader=is_leader, request_options=request_options
        )
        return _response.data

    def list_affiliations(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Paginated affiliations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.list_affiliations()
        """
        _response = self._raw_client.list_affiliations(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    def create_affiliation(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Affiliation:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Created affiliation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.create_affiliation(
            name="name",
        )
        """
        _response = self._raw_client.create_affiliation(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    def get_affiliation(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Affiliation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.get_affiliation(
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.get_affiliation(affiliation_id, request_options=request_options)
        return _response.data

    def delete_affiliation(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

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
        client.affiliations.delete_affiliation(
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.delete_affiliation(affiliation_id, request_options=request_options)
        return _response.data

    def update_affiliation(
        self,
        affiliation_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Updated affiliation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.update_affiliation(
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.update_affiliation(
            affiliation_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def upload_affiliation_sigil(
        self,
        affiliation_id: str,
        *,
        filename: str,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadSigilResponse:
        """
        Parameters
        ----------
        affiliation_id : str

        filename : str

        content : str
            Base64-encoded image content (with optional data URL prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadSigilResponse
            Sigil uploaded

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.affiliations.upload_affiliation_sigil(
            affiliation_id="affiliationId",
            filename="filename",
            content="content",
        )
        """
        _response = self._raw_client.upload_affiliation_sigil(
            affiliation_id, filename=filename, content=content, request_options=request_options
        )
        return _response.data

    def delete_affiliation_sigil(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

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
        client.affiliations.delete_affiliation_sigil(
            affiliation_id="affiliationId",
        )
        """
        _response = self._raw_client.delete_affiliation_sigil(affiliation_id, request_options=request_options)
        return _response.data


class AsyncAffiliationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAffiliationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAffiliationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAffiliationsClient
        """
        return self._raw_client

    async def list_affiliation_members(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AffiliationMember]:
        """
        Parameters
        ----------
        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AffiliationMember]
            List of affiliation members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.list_affiliation_members(
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_affiliation_members(affiliation_id, request_options=request_options)
        return _response.data

    async def add_affiliation_member(
        self, affiliation_id: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Updated affiliation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.add_affiliation_member(
                affiliation_id="affiliationId",
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_affiliation_member(
            affiliation_id, alter_id=alter_id, request_options=request_options
        )
        return _response.data

    async def remove_affiliation_member(
        self, affiliation_id: str, member_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

        member_id : str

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
            await client.affiliations.remove_affiliation_member(
                affiliation_id="affiliationId",
                member_id="memberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_affiliation_member(
            affiliation_id, member_id, request_options=request_options
        )
        return _response.data

    async def update_affiliation_member(
        self,
        affiliation_id: str,
        member_id: str,
        *,
        is_leader: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliationMember:
        """
        Parameters
        ----------
        affiliation_id : str

        member_id : str

        is_leader : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliationMember
            Updated member

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.update_affiliation_member(
                affiliation_id="affiliationId",
                member_id="memberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_affiliation_member(
            affiliation_id, member_id, is_leader=is_leader, request_options=request_options
        )
        return _response.data

    async def list_affiliations(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAffiliationResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAffiliationResponse
            Paginated affiliations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.list_affiliations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_affiliations(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    async def create_affiliation(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Affiliation:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Created affiliation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.create_affiliation(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_affiliation(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_affiliation(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Affiliation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.get_affiliation(
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_affiliation(affiliation_id, request_options=request_options)
        return _response.data

    async def delete_affiliation(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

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
            await client.affiliations.delete_affiliation(
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_affiliation(affiliation_id, request_options=request_options)
        return _response.data

    async def update_affiliation(
        self,
        affiliation_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Affiliation:
        """
        Parameters
        ----------
        affiliation_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Affiliation
            Updated affiliation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.update_affiliation(
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_affiliation(
            affiliation_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def upload_affiliation_sigil(
        self,
        affiliation_id: str,
        *,
        filename: str,
        content: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadSigilResponse:
        """
        Parameters
        ----------
        affiliation_id : str

        filename : str

        content : str
            Base64-encoded image content (with optional data URL prefix)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadSigilResponse
            Sigil uploaded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.affiliations.upload_affiliation_sigil(
                affiliation_id="affiliationId",
                filename="filename",
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_affiliation_sigil(
            affiliation_id, filename=filename, content=content, request_options=request_options
        )
        return _response.data

    async def delete_affiliation_sigil(
        self, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        affiliation_id : str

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
            await client.affiliations.delete_affiliation_sigil(
                affiliation_id="affiliationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_affiliation_sigil(affiliation_id, request_options=request_options)
        return _response.data
