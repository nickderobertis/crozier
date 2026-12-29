

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.mediation import Mediation
from ..types.mediation_type import MediationType
from .raw_client import AsyncRawMediationIndividualClient, RawMediationIndividualClient


OMIT = typing.cast(typing.Any, ...)


class MediationIndividualClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediationIndividualClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediationIndividualClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediationIndividualClient
        """
        return self._raw_client

    def get_a_global_mediation_squence(
        self,
        mediation_policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Mediation:
        """
        This operation can be used to retrieve a particular global mediation policy.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Mediation
            OK.
            Mediation Sequence returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mediation_individual.get_a_global_mediation_squence(
            mediation_policy_id="mediationPolicyId",
        )
        """
        _response = self._raw_client.get_a_global_mediation_squence(
            mediation_policy_id,
            if_none_match=if_none_match,
            if_modified_since=if_modified_since,
            request_options=request_options,
        )
        return _response.data

    def update_an_mediation_policy(
        self,
        mediation_policy_id: str,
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
        This operation can be used to update an existing API.
        But the properties `name`, `version`, `context`, `provider`, `state` will not be changed by this operation.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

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
            Successful response with updated API object

        Examples
        --------
        from fern import FernApi, MediationType

        client = FernApi()
        client.mediation_individual.update_an_mediation_policy(
            mediation_policy_id="mediationPolicyId",
            config='<sequence xmlns="http://ws.apache.org/ns/synapse" name="log_in_message"> <log level="full"> <property name="IN_MESSAGE" value="IN_MESSAGE_21133232"/> </log> </sequence>',
            name="json_fault.xml",
            type=MediationType.IN,
        )
        """
        _response = self._raw_client.update_an_mediation_policy(
            mediation_policy_id,
            config=config,
            name=name,
            type=type,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def delete_an_api(
        self,
        mediation_policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to delete an existing API proving the Id of the API.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mediation_individual.delete_an_api(
            mediation_policy_id="mediationPolicyId",
        )
        """
        _response = self._raw_client.delete_an_api(
            mediation_policy_id,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            request_options=request_options,
        )
        return _response.data


class AsyncMediationIndividualClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediationIndividualClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediationIndividualClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediationIndividualClient
        """
        return self._raw_client

    async def get_a_global_mediation_squence(
        self,
        mediation_policy_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        if_modified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Mediation:
        """
        This operation can be used to retrieve a particular global mediation policy.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        if_modified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header of the
            formerly retrieved variant of the resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Mediation
            OK.
            Mediation Sequence returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mediation_individual.get_a_global_mediation_squence(
                mediation_policy_id="mediationPolicyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_global_mediation_squence(
            mediation_policy_id,
            if_none_match=if_none_match,
            if_modified_since=if_modified_since,
            request_options=request_options,
        )
        return _response.data

    async def update_an_mediation_policy(
        self,
        mediation_policy_id: str,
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
        This operation can be used to update an existing API.
        But the properties `name`, `version`, `context`, `provider`, `state` will not be changed by this operation.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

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
            Successful response with updated API object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediationType

        client = AsyncFernApi()


        async def main() -> None:
            await client.mediation_individual.update_an_mediation_policy(
                mediation_policy_id="mediationPolicyId",
                config='<sequence xmlns="http://ws.apache.org/ns/synapse" name="log_in_message"> <log level="full"> <property name="IN_MESSAGE" value="IN_MESSAGE_21133232"/> </log> </sequence>',
                name="json_fault.xml",
                type=MediationType.IN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_mediation_policy(
            mediation_policy_id,
            config=config,
            name=name,
            type=type,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def delete_an_api(
        self,
        mediation_policy_id: str,
        *,
        if_match: typing.Optional[str] = None,
        if_unmodified_since: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This operation can be used to delete an existing API proving the Id of the API.

        Parameters
        ----------
        mediation_policy_id : str
            Mediation policy Id

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        if_unmodified_since : typing.Optional[str]
            Validator for conditional requests; based on Last Modified header.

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
            await client.mediation_individual.delete_an_api(
                mediation_policy_id="mediationPolicyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_api(
            mediation_policy_id,
            if_match=if_match,
            if_unmodified_since=if_unmodified_since,
            request_options=request_options,
        )
        return _response.data
