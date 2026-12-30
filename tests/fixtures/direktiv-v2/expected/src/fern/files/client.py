

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawFilesClient, RawFilesClient
from .types.get_api_v2namespaces_namespace_files_path_response import GetApiV2NamespacesNamespaceFilesPathResponse
from .types.patch_api_v2namespaces_namespace_files_path_response import PatchApiV2NamespacesNamespaceFilesPathResponse
from .types.post_api_v2namespaces_namespace_files_path_request_type import (
    PostApiV2NamespacesNamespaceFilesPathRequestType,
)
from .types.post_api_v2namespaces_namespace_files_path_response import PostApiV2NamespacesNamespaceFilesPathResponse


OMIT = typing.cast(typing.Any, ...)


class FilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFilesClient
        """
        return self._raw_client

    def read_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to read (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node data

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.files.read_any_node_in_the_filesystem_tree(
            namespace="namespace",
            path="path",
        )
        """
        _response = self._raw_client.read_any_node_in_the_filesystem_tree(
            namespace, path, request_options=request_options
        )
        return _response.data

    def create_a_node_in_the_filesystem_tree(
        self,
        namespace: str,
        path: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the parent node (with slashes)

        name : typing.Optional[str]
            name of the node(file or directory name)

        type : typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType]
            type of the node

        mime_type : typing.Optional[str]
            (only with type != directory) mime type of the file content

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.files.create_a_node_in_the_filesystem_tree(
            namespace="namespace",
            path="path",
        )
        """
        _response = self._raw_client.create_a_node_in_the_filesystem_tree(
            namespace, path, name=name, type=type, mime_type=mime_type, data=data, request_options=request_options
        )
        return _response.data

    def delete_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to delete (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.files.delete_any_node_in_the_filesystem_tree(
            namespace="namespace",
            path="path",
        )
        """
        _response = self._raw_client.delete_any_node_in_the_filesystem_tree(
            namespace, path, request_options=request_options
        )
        return _response.data

    def update_a_node_in_the_filesystem_tree_change_path_or_data(
        self,
        namespace: str,
        path_path_param: str,
        *,
        path: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path_path_param : str
            path of the parent node (with slashes)

        path : typing.Optional[str]
            the new absolute path of the node(file or directory name)

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.files.update_a_node_in_the_filesystem_tree_change_path_or_data(
            namespace="namespace",
            path_path_param="path",
        )
        """
        _response = self._raw_client.update_a_node_in_the_filesystem_tree_change_path_or_data(
            namespace, path_path_param, path=path, data=data, request_options=request_options
        )
        return _response.data


class AsyncFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFilesClient
        """
        return self._raw_client

    async def read_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to read (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.files.read_any_node_in_the_filesystem_tree(
                namespace="namespace",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_any_node_in_the_filesystem_tree(
            namespace, path, request_options=request_options
        )
        return _response.data

    async def create_a_node_in_the_filesystem_tree(
        self,
        namespace: str,
        path: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the parent node (with slashes)

        name : typing.Optional[str]
            name of the node(file or directory name)

        type : typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType]
            type of the node

        mime_type : typing.Optional[str]
            (only with type != directory) mime type of the file content

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.files.create_a_node_in_the_filesystem_tree(
                namespace="namespace",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_node_in_the_filesystem_tree(
            namespace, path, name=name, type=type, mime_type=mime_type, data=data, request_options=request_options
        )
        return _response.data

    async def delete_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to delete (with slashes)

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
            await client.files.delete_any_node_in_the_filesystem_tree(
                namespace="namespace",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_any_node_in_the_filesystem_tree(
            namespace, path, request_options=request_options
        )
        return _response.data

    async def update_a_node_in_the_filesystem_tree_change_path_or_data(
        self,
        namespace: str,
        path_path_param: str,
        *,
        path: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceFilesPathResponse:
        """
        Parameters
        ----------
        namespace : str

        path_path_param : str
            path of the parent node (with slashes)

        path : typing.Optional[str]
            the new absolute path of the node(file or directory name)

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceFilesPathResponse
            filesystem tree node updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.files.update_a_node_in_the_filesystem_tree_change_path_or_data(
                namespace="namespace",
                path_path_param="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_node_in_the_filesystem_tree_change_path_or_data(
            namespace, path_path_param, path=path, data=data, request_options=request_options
        )
        return _response.data
