

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.permit import Permit
from ..types.permit_status import PermitStatus
from .raw_client import AsyncRawPermitsClient, RawPermitsClient


OMIT = typing.cast(typing.Any, ...)


class PermitsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPermitsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPermitsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPermitsClient
        """
        return self._raw_client

    def read_permits(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Permit]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Permit]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.read_permits(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_permits(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def issue_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        permit_type: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_until: typing.Optional[dt.date] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        status: typing.Optional[PermitStatus] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique id

        permit_type : typing.Optional[str]
            The type of permit (namespace-defined)

        valid_from : typing.Optional[dt.date]
            Valid from (decision date). Defaults to today when omitted.

        valid_until : typing.Optional[dt.date]
            Valid until and including. Open-ended when omitted.

        conditions : typing.Optional[str]
            Conditions for the permit

        status : typing.Optional[PermitStatus]
            Status

        created : typing.Optional[dt.datetime]
            Created

        modified : typing.Optional[dt.datetime]
            Modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.issue_permit(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.issue_permit(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            permit_type=permit_type,
            valid_from=valid_from,
            valid_until=valid_until,
            conditions=conditions,
            status=status,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def revoke_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.revoke_permit(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            permit_id="permitId",
        )
        """
        _response = self._raw_client.revoke_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data

    def revoke_all_permits(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.revoke_all_permits(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.revoke_all_permits(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def read_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Permit:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Permit
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.read_permit(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            permit_id="permitId",
        )
        """
        _response = self._raw_client.read_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data

    def delete_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.permits.delete_permit(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            permit_id="permitId",
        )
        """
        _response = self._raw_client.delete_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data


class AsyncPermitsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPermitsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPermitsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPermitsClient
        """
        return self._raw_client

    async def read_permits(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Permit]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Permit]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.permits.read_permits(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_permits(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def issue_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        permit_type: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_until: typing.Optional[dt.date] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        status: typing.Optional[PermitStatus] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique id

        permit_type : typing.Optional[str]
            The type of permit (namespace-defined)

        valid_from : typing.Optional[dt.date]
            Valid from (decision date). Defaults to today when omitted.

        valid_until : typing.Optional[dt.date]
            Valid until and including. Open-ended when omitted.

        conditions : typing.Optional[str]
            Conditions for the permit

        status : typing.Optional[PermitStatus]
            Status

        created : typing.Optional[dt.datetime]
            Created

        modified : typing.Optional[dt.datetime]
            Modified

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
            await client.permits.issue_permit(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_permit(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            permit_type=permit_type,
            valid_from=valid_from,
            valid_until=valid_until,
            conditions=conditions,
            status=status,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def revoke_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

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
            await client.permits.revoke_permit(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                permit_id="permitId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data

    async def revoke_all_permits(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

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
            await client.permits.revoke_all_permits(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_all_permits(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def read_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Permit:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Permit
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.permits.read_permit(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                permit_id="permitId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data

    async def delete_permit(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        permit_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        permit_id : str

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
            await client.permits.delete_permit(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                permit_id="permitId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_permit(
            municipality_id, namespace, errand_id, permit_id, request_options=request_options
        )
        return _response.data
