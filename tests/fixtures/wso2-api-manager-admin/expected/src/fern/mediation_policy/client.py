

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.mediation import Mediation
from ..types.mediation_type import MediationType
from .raw_client import AsyncRawMediationPolicyClient, RawMediationPolicyClient


OMIT = typing.cast(typing.Any, ...)


class MediationPolicyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediationPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediationPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediationPolicyClient
        """
        return self._raw_client

    def upload_a_global_mediation_policy(
        self,
        *,
        config: str,
        name: str,
        type: MediationType,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Mediation:
        """
        This operation can be used to upload a global mediatoin policy to the registry. The file to be uploaded should be given as a form data parameter `file`.

        Parameters
        ----------
        config : str

        name : str

        type : MediationType

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Mediation
            OK.
            mediation policy uploaded

        Examples
        --------
        from fern import FernApi, MediationType

        client = FernApi()
        client.mediation_policy.upload_a_global_mediation_policy(
            config='<sequence xmlns="http://ws.apache.org/ns/synapse" name="log_in_message"> <log level="full"> <property name="IN_MESSAGE" value="IN_MESSAGE_21133232"/> </log> </sequence>',
            name="json_fault.xml",
            type=MediationType.IN,
        )
        """
        _response = self._raw_client.upload_a_global_mediation_policy(
            config=config,
            name=name,
            type=type,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            id=id,
            request_options=request_options,
        )
        return _response.data


class AsyncMediationPolicyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediationPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediationPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediationPolicyClient
        """
        return self._raw_client

    async def upload_a_global_mediation_policy(
        self,
        *,
        config: str,
        name: str,
        type: MediationType,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Mediation:
        """
        This operation can be used to upload a global mediatoin policy to the registry. The file to be uploaded should be given as a form data parameter `file`.

        Parameters
        ----------
        config : str

        name : str

        type : MediationType

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Mediation
            OK.
            mediation policy uploaded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediationType

        client = AsyncFernApi()


        async def main() -> None:
            await client.mediation_policy.upload_a_global_mediation_policy(
                config='<sequence xmlns="http://ws.apache.org/ns/synapse" name="log_in_message"> <log level="full"> <property name="IN_MESSAGE" value="IN_MESSAGE_21133232"/> </log> </sequence>',
                name="json_fault.xml",
                type=MediationType.IN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_a_global_mediation_policy(
            config=config,
            name=name,
            type=type,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            id=id,
            request_options=request_options,
        )
        return _response.data
