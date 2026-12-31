

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lookup import Lookup
from .raw_client import AsyncRawMetadataClient, RawMetadataClient
from .types.create_lookup_request_kind import CreateLookupRequestKind
from .types.delete_lookup_request_kind import DeleteLookupRequestKind
from .types.read_lookup_request_kind import ReadLookupRequestKind
from .types.read_lookups_request_kind import ReadLookupsRequestKind
from .types.update_lookup_request_kind import UpdateLookupRequestKind


OMIT = typing.cast(typing.Any, ...)


class MetadataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetadataClient
        """
        return self._raw_client

    def read_lookups(
        self,
        municipality_id: str,
        namespace: str,
        *,
        kind: ReadLookupsRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Lookup]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        kind : ReadLookupsRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Lookup]
            Successful Operation

        Examples
        --------
        from fern.metadata import ReadLookupsRequestKind

        from fern import FernApi

        client = FernApi()
        client.metadata.read_lookups(
            municipality_id="municipalityId",
            namespace="namespace",
            kind=ReadLookupsRequestKind.CATEGORY,
        )
        """
        _response = self._raw_client.read_lookups(
            municipality_id, namespace, kind=kind, request_options=request_options
        )
        return _response.data

    def create_lookup(
        self,
        municipality_id: str,
        namespace: str,
        *,
        kind: CreateLookupRequestKind,
        name: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        kind : CreateLookupRequestKind
            Lookup kind

        name : typing.Optional[str]
            Name (machine-friendly key) of the lookup

        display_name : typing.Optional[str]
            Display name

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.metadata import CreateLookupRequestKind

        from fern import FernApi

        client = FernApi()
        client.metadata.create_lookup(
            municipality_id="municipalityId",
            namespace="namespace",
            kind=CreateLookupRequestKind.CATEGORY,
        )
        """
        _response = self._raw_client.create_lookup(
            municipality_id,
            namespace,
            kind=kind,
            name=name,
            display_name=display_name,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def read_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name: str,
        *,
        kind: ReadLookupRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lookup:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name : str

        kind : ReadLookupRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lookup
            Successful Operation

        Examples
        --------
        from fern.metadata import ReadLookupRequestKind

        from fern import FernApi

        client = FernApi()
        client.metadata.read_lookup(
            municipality_id="municipalityId",
            namespace="namespace",
            name="name",
            kind=ReadLookupRequestKind.CATEGORY,
        )
        """
        _response = self._raw_client.read_lookup(
            municipality_id, namespace, name, kind=kind, request_options=request_options
        )
        return _response.data

    def delete_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name: str,
        *,
        kind: DeleteLookupRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name : str

        kind : DeleteLookupRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.metadata import DeleteLookupRequestKind

        from fern import FernApi

        client = FernApi()
        client.metadata.delete_lookup(
            municipality_id="municipalityId",
            namespace="namespace",
            name="name",
            kind=DeleteLookupRequestKind.CATEGORY,
        )
        """
        _response = self._raw_client.delete_lookup(
            municipality_id, namespace, name, kind=kind, request_options=request_options
        )
        return _response.data

    def update_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name_: str,
        *,
        kind: UpdateLookupRequestKind,
        name: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name_ : str

        kind : UpdateLookupRequestKind
            Lookup kind

        name : typing.Optional[str]
            Name (machine-friendly key) of the lookup

        display_name : typing.Optional[str]
            Display name

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.metadata import UpdateLookupRequestKind

        from fern import FernApi

        client = FernApi()
        client.metadata.update_lookup(
            municipality_id="municipalityId",
            namespace="namespace",
            name_="name",
            kind=UpdateLookupRequestKind.CATEGORY,
        )
        """
        _response = self._raw_client.update_lookup(
            municipality_id,
            namespace,
            name_,
            kind=kind,
            name=name,
            display_name=display_name,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data


class AsyncMetadataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetadataClient
        """
        return self._raw_client

    async def read_lookups(
        self,
        municipality_id: str,
        namespace: str,
        *,
        kind: ReadLookupsRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Lookup]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        kind : ReadLookupsRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Lookup]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern.metadata import ReadLookupsRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata.read_lookups(
                municipality_id="municipalityId",
                namespace="namespace",
                kind=ReadLookupsRequestKind.CATEGORY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_lookups(
            municipality_id, namespace, kind=kind, request_options=request_options
        )
        return _response.data

    async def create_lookup(
        self,
        municipality_id: str,
        namespace: str,
        *,
        kind: CreateLookupRequestKind,
        name: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        kind : CreateLookupRequestKind
            Lookup kind

        name : typing.Optional[str]
            Name (machine-friendly key) of the lookup

        display_name : typing.Optional[str]
            Display name

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.metadata import CreateLookupRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata.create_lookup(
                municipality_id="municipalityId",
                namespace="namespace",
                kind=CreateLookupRequestKind.CATEGORY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_lookup(
            municipality_id,
            namespace,
            kind=kind,
            name=name,
            display_name=display_name,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def read_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name: str,
        *,
        kind: ReadLookupRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lookup:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name : str

        kind : ReadLookupRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lookup
            Successful Operation

        Examples
        --------
        import asyncio

        from fern.metadata import ReadLookupRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata.read_lookup(
                municipality_id="municipalityId",
                namespace="namespace",
                name="name",
                kind=ReadLookupRequestKind.CATEGORY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_lookup(
            municipality_id, namespace, name, kind=kind, request_options=request_options
        )
        return _response.data

    async def delete_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name: str,
        *,
        kind: DeleteLookupRequestKind,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name : str

        kind : DeleteLookupRequestKind
            Lookup kind

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.metadata import DeleteLookupRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata.delete_lookup(
                municipality_id="municipalityId",
                namespace="namespace",
                name="name",
                kind=DeleteLookupRequestKind.CATEGORY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_lookup(
            municipality_id, namespace, name, kind=kind, request_options=request_options
        )
        return _response.data

    async def update_lookup(
        self,
        municipality_id: str,
        namespace: str,
        name_: str,
        *,
        kind: UpdateLookupRequestKind,
        name: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        name_ : str

        kind : UpdateLookupRequestKind
            Lookup kind

        name : typing.Optional[str]
            Name (machine-friendly key) of the lookup

        display_name : typing.Optional[str]
            Display name

        created : typing.Optional[dt.datetime]
            Created timestamp

        modified : typing.Optional[dt.datetime]
            Modified timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.metadata import UpdateLookupRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata.update_lookup(
                municipality_id="municipalityId",
                namespace="namespace",
                name_="name",
                kind=UpdateLookupRequestKind.CATEGORY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_lookup(
            municipality_id,
            namespace,
            name_,
            kind=kind,
            name=name,
            display_name=display_name,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data
