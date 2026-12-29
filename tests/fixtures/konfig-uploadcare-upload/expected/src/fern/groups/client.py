

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.expire_type import ExpireType
from ..types.group_info import GroupInfo
from ..types.project_public_key_type import ProjectPublicKeyType
from ..types.signature_type import SignatureType
from .raw_client import AsyncRawGroupsClient, RawGroupsClient


OMIT = typing.cast(typing.Any, ...)


class GroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGroupsClient
        """
        return self._raw_client

    def create_files_group(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        files: typing.List[str],
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GroupInfo:
        """
        Create a file group from a set of already uploaded files.

        The most common use case for creating a file group is when a user uploads
        multiple files at once and then wants to display them together.

        **Note:** A group itself and files within it MUST belong to the same project.

        **Note:** Groups are immutable and the only way to add/remove a file to a group
        is to create a new one.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        files : typing.List[str]
            Set of files you want to add to the group.
            Each element can be a file UUID with or without the applied image
            processing operations.

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupInfo
            The group was created successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups.create_files_group(
            pub_key="caa9d29da887ee88ffe6",
            files=["files[]"],
        )
        """
        _response = self._raw_client.create_files_group(
            pub_key=pub_key, files=files, signature=signature, expire=expire, request_options=request_options
        )
        return _response.data

    def files_group_info(
        self, *, pub_key: ProjectPublicKeyType, group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GroupInfo:
        """
        Returns a JSON object with information about a file group (when the group was created,
        number of the files in the group, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        group_id : str
            Group's unique ID. Group IDs look like `UUID~N`, where the `~N` part reflects the number of the files in the group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupInfo
            File group information was retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.groups.files_group_info(
            pub_key="caa9d29da887ee88ffe6",
            group_id="d52d7136-a2e5-4338-9f45-affbf83b857d~2",
        )
        """
        _response = self._raw_client.files_group_info(
            pub_key=pub_key, group_id=group_id, request_options=request_options
        )
        return _response.data


class AsyncGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGroupsClient
        """
        return self._raw_client

    async def create_files_group(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        files: typing.List[str],
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GroupInfo:
        """
        Create a file group from a set of already uploaded files.

        The most common use case for creating a file group is when a user uploads
        multiple files at once and then wants to display them together.

        **Note:** A group itself and files within it MUST belong to the same project.

        **Note:** Groups are immutable and the only way to add/remove a file to a group
        is to create a new one.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        files : typing.List[str]
            Set of files you want to add to the group.
            Each element can be a file UUID with or without the applied image
            processing operations.

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupInfo
            The group was created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups.create_files_group(
                pub_key="caa9d29da887ee88ffe6",
                files=["files[]"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_files_group(
            pub_key=pub_key, files=files, signature=signature, expire=expire, request_options=request_options
        )
        return _response.data

    async def files_group_info(
        self, *, pub_key: ProjectPublicKeyType, group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GroupInfo:
        """
        Returns a JSON object with information about a file group (when the group was created,
        number of the files in the group, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        group_id : str
            Group's unique ID. Group IDs look like `UUID~N`, where the `~N` part reflects the number of the files in the group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupInfo
            File group information was retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.groups.files_group_info(
                pub_key="caa9d29da887ee88ffe6",
                group_id="d52d7136-a2e5-4338-9f45-affbf83b857d~2",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.files_group_info(
            pub_key=pub_key, group_id=group_id, request_options=request_options
        )
        return _response.data
