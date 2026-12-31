

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.referral import Referral
from ..types.referral_status import ReferralStatus
from .raw_client import AsyncRawReferralsClient, RawReferralsClient


OMIT = typing.cast(typing.Any, ...)


class ReferralsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReferralsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReferralsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReferralsClient
        """
        return self._raw_client

    def read_referrals(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Referral]:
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
        typing.List[Referral]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.referrals.read_referrals(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_referrals(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def create_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        authority: typing.Optional[str] = OMIT,
        recipient: typing.Optional[str] = OMIT,
        sent_at: typing.Optional[dt.date] = OMIT,
        due_at: typing.Optional[dt.date] = OMIT,
        response_text: typing.Optional[str] = OMIT,
        status: typing.Optional[ReferralStatus] = OMIT,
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

        authority : typing.Optional[str]
            The receiving authority (namespace-defined)

        recipient : typing.Optional[str]
            Recipient (name/unit)

        sent_at : typing.Optional[dt.date]
            Date the referral was sent. Defaults to today when omitted.

        due_at : typing.Optional[dt.date]
            Response due date

        response_text : typing.Optional[str]
            Response to the referral

        status : typing.Optional[ReferralStatus]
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
        client.referrals.create_referral(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.create_referral(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            authority=authority,
            recipient=recipient,
            sent_at=sent_at,
            due_at=due_at,
            response_text=response_text,
            status=status,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def register_response(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        response_text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

        response_text : str
            Response to the referral

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.referrals.register_response(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            referral_id="referralId",
            response_text="The authority has no objection.",
        )
        """
        _response = self._raw_client.register_response(
            municipality_id,
            namespace,
            errand_id,
            referral_id,
            response_text=response_text,
            request_options=request_options,
        )
        return _response.data

    def read_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Referral:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Referral
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.referrals.read_referral(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            referral_id="referralId",
        )
        """
        _response = self._raw_client.read_referral(
            municipality_id, namespace, errand_id, referral_id, request_options=request_options
        )
        return _response.data

    def delete_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.referrals.delete_referral(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            referral_id="referralId",
        )
        """
        _response = self._raw_client.delete_referral(
            municipality_id, namespace, errand_id, referral_id, request_options=request_options
        )
        return _response.data


class AsyncReferralsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReferralsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReferralsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReferralsClient
        """
        return self._raw_client

    async def read_referrals(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Referral]:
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
        typing.List[Referral]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.referrals.read_referrals(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_referrals(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def create_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        authority: typing.Optional[str] = OMIT,
        recipient: typing.Optional[str] = OMIT,
        sent_at: typing.Optional[dt.date] = OMIT,
        due_at: typing.Optional[dt.date] = OMIT,
        response_text: typing.Optional[str] = OMIT,
        status: typing.Optional[ReferralStatus] = OMIT,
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

        authority : typing.Optional[str]
            The receiving authority (namespace-defined)

        recipient : typing.Optional[str]
            Recipient (name/unit)

        sent_at : typing.Optional[dt.date]
            Date the referral was sent. Defaults to today when omitted.

        due_at : typing.Optional[dt.date]
            Response due date

        response_text : typing.Optional[str]
            Response to the referral

        status : typing.Optional[ReferralStatus]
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
            await client.referrals.create_referral(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_referral(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            authority=authority,
            recipient=recipient,
            sent_at=sent_at,
            due_at=due_at,
            response_text=response_text,
            status=status,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def register_response(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        response_text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

        response_text : str
            Response to the referral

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
            await client.referrals.register_response(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                referral_id="referralId",
                response_text="The authority has no objection.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_response(
            municipality_id,
            namespace,
            errand_id,
            referral_id,
            response_text=response_text,
            request_options=request_options,
        )
        return _response.data

    async def read_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Referral:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Referral
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.referrals.read_referral(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                referral_id="referralId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_referral(
            municipality_id, namespace, errand_id, referral_id, request_options=request_options
        )
        return _response.data

    async def delete_referral(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        referral_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        referral_id : str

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
            await client.referrals.delete_referral(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                referral_id="referralId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_referral(
            municipality_id, namespace, errand_id, referral_id, request_options=request_options
        )
        return _response.data
