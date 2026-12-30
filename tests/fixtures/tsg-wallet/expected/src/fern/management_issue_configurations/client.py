

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.issue_configuration_dto import IssueConfigurationDto
from .raw_client import AsyncRawManagementIssueConfigurationsClient, RawManagementIssueConfigurationsClient


OMIT = typing.cast(typing.Any, ...)


class ManagementIssueConfigurationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementIssueConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementIssueConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementIssueConfigurationsClient
        """
        return self._raw_client

    def issue_configuration_management_controller_get_issue_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IssueConfigurationDto]:
        """
        Retrieve all issue configurations registered in this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IssueConfigurationDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_issue_configurations.issue_configuration_management_controller_get_issue_configurations()
        """
        _response = self._raw_client.issue_configuration_management_controller_get_issue_configurations(
            request_options=request_options
        )
        return _response.data

    def issue_configuration_management_controller_add_issue_configuration(
        self,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueConfigurationDto:
        """
        Register a new issue configuration in this wallet

        Parameters
        ----------
        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueConfigurationDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_issue_configurations.issue_configuration_management_controller_add_issue_configuration(
            id="http://example.com/context",
            credential_type="VerifiableCredential",
        )
        """
        _response = self._raw_client.issue_configuration_management_controller_add_issue_configuration(
            id=id,
            credential_type=credential_type,
            proof_type=proof_type,
            document_url=document_url,
            document=document,
            schema=schema,
            name=name,
            description=description,
            background_color=background_color,
            background_image=background_image,
            text_color=text_color,
            request_options=request_options,
        )
        return _response.data

    def issue_configuration_management_controller_update_issue_configuration(
        self,
        id_: str,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueConfigurationDto:
        """
        Update an existing issue configuration in this wallet

        Parameters
        ----------
        id_ : str

        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueConfigurationDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_issue_configurations.issue_configuration_management_controller_update_issue_configuration(
            id_="id",
            id="http://example.com/context",
            credential_type="VerifiableCredential",
        )
        """
        _response = self._raw_client.issue_configuration_management_controller_update_issue_configuration(
            id_,
            id=id,
            credential_type=credential_type,
            proof_type=proof_type,
            document_url=document_url,
            document=document,
            schema=schema,
            name=name,
            description=description,
            background_color=background_color,
            background_image=background_image,
            text_color=text_color,
            request_options=request_options,
        )
        return _response.data

    def issue_configuration_management_controller_delete_issue_configuration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing issue configuration in this wallet

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_issue_configurations.issue_configuration_management_controller_delete_issue_configuration(
            id="id",
        )
        """
        _response = self._raw_client.issue_configuration_management_controller_delete_issue_configuration(
            id, request_options=request_options
        )
        return _response.data


class AsyncManagementIssueConfigurationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementIssueConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementIssueConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementIssueConfigurationsClient
        """
        return self._raw_client

    async def issue_configuration_management_controller_get_issue_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IssueConfigurationDto]:
        """
        Retrieve all issue configurations registered in this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IssueConfigurationDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_issue_configurations.issue_configuration_management_controller_get_issue_configurations()


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_configuration_management_controller_get_issue_configurations(
            request_options=request_options
        )
        return _response.data

    async def issue_configuration_management_controller_add_issue_configuration(
        self,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueConfigurationDto:
        """
        Register a new issue configuration in this wallet

        Parameters
        ----------
        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueConfigurationDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_issue_configurations.issue_configuration_management_controller_add_issue_configuration(
                id="http://example.com/context",
                credential_type="VerifiableCredential",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_configuration_management_controller_add_issue_configuration(
            id=id,
            credential_type=credential_type,
            proof_type=proof_type,
            document_url=document_url,
            document=document,
            schema=schema,
            name=name,
            description=description,
            background_color=background_color,
            background_image=background_image,
            text_color=text_color,
            request_options=request_options,
        )
        return _response.data

    async def issue_configuration_management_controller_update_issue_configuration(
        self,
        id_: str,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueConfigurationDto:
        """
        Update an existing issue configuration in this wallet

        Parameters
        ----------
        id_ : str

        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueConfigurationDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_issue_configurations.issue_configuration_management_controller_update_issue_configuration(
                id_="id",
                id="http://example.com/context",
                credential_type="VerifiableCredential",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_configuration_management_controller_update_issue_configuration(
            id_,
            id=id,
            credential_type=credential_type,
            proof_type=proof_type,
            document_url=document_url,
            document=document,
            schema=schema,
            name=name,
            description=description,
            background_color=background_color,
            background_image=background_image,
            text_color=text_color,
            request_options=request_options,
        )
        return _response.data

    async def issue_configuration_management_controller_delete_issue_configuration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing issue configuration in this wallet

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_issue_configurations.issue_configuration_management_controller_delete_issue_configuration(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_configuration_management_controller_delete_issue_configuration(
            id, request_options=request_options
        )
        return _response.data
