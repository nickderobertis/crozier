

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawVariablesClient, RawVariablesClient
from .types.get_api_v2namespaces_namespace_variables_response import GetApiV2NamespacesNamespaceVariablesResponse
from .types.get_api_v2namespaces_namespace_variables_variable_id_response import (
    GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
)
from .types.patch_api_v2namespaces_namespace_variables_variable_id_response import (
    PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
)
from .types.post_api_v2namespaces_namespace_variables_response import PostApiV2NamespacesNamespaceVariablesResponse


OMIT = typing.cast(typing.Any, ...)


class VariablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVariablesClient
        """
        return self._raw_client

    def gets_all_direktiv_variables_in_a_namespace(
        self,
        namespace: str,
        *,
        workflow_path: typing.Optional[str] = None,
        instance_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceVariablesResponse:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : typing.Optional[str]
            When set, the list will contain all variables under this workflow path

        instance_id : typing.Optional[str]
            When set, the list will contain all variables under this instance id

        name : typing.Optional[str]
            When set, the list will contain only variables having this name. Empty list return when the filter matches to no variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceVariablesResponse
            list of direktiv variables

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.gets_all_direktiv_variables_in_a_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.gets_all_direktiv_variables_in_a_namespace(
            namespace, workflow_path=workflow_path, instance_id=instance_id, name=name, request_options=request_options
        )
        return _response.data

    def creates_a_new_direktiv_variable(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        workflow_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceVariablesResponse:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        workflow_path : typing.Optional[str]
            (only when linking to a workflow) path string to a workflow file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceVariablesResponse
            data of the created direktiv variable

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.creates_a_new_direktiv_variable(
            namespace="namespace",
        )
        """
        _response = self._raw_client.creates_a_new_direktiv_variable(
            namespace,
            name=name,
            mime_type=mime_type,
            data=data,
            workflow_path=workflow_path,
            request_options=request_options,
        )
        return _response.data

    def removes_multiple_direktiv_variables(
        self,
        namespace: str,
        *,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        ids : typing.Optional[str]
            Comma separated string of variables ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.removes_multiple_direktiv_variables(
            namespace="namespace",
        )
        """
        _response = self._raw_client.removes_multiple_direktiv_variables(
            namespace, ids=ids, request_options=request_options
        )
        return _response.data

    def fetches_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceVariablesVariableIdResponse:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceVariablesVariableIdResponse
            data of the direktiv  variable

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.fetches_a_direktiv_variable(
            namespace="namespace",
            variable_id="variableID",
        )
        """
        _response = self._raw_client.fetches_a_direktiv_variable(
            namespace, variable_id, request_options=request_options
        )
        return _response.data

    def removes_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.removes_a_direktiv_variable(
            namespace="namespace",
            variable_id="variableID",
        )
        """
        _response = self._raw_client.removes_a_direktiv_variable(
            namespace, variable_id, request_options=request_options
        )
        return _response.data

    def updates_a_direktiv_variable(
        self,
        namespace: str,
        variable_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceVariablesVariableIdResponse:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceVariablesVariableIdResponse
            data of the updated direktiv variable

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.variables.updates_a_direktiv_variable(
            namespace="namespace",
            variable_id="variableID",
        )
        """
        _response = self._raw_client.updates_a_direktiv_variable(
            namespace, variable_id, name=name, mime_type=mime_type, data=data, request_options=request_options
        )
        return _response.data


class AsyncVariablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVariablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVariablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVariablesClient
        """
        return self._raw_client

    async def gets_all_direktiv_variables_in_a_namespace(
        self,
        namespace: str,
        *,
        workflow_path: typing.Optional[str] = None,
        instance_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceVariablesResponse:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : typing.Optional[str]
            When set, the list will contain all variables under this workflow path

        instance_id : typing.Optional[str]
            When set, the list will contain all variables under this instance id

        name : typing.Optional[str]
            When set, the list will contain only variables having this name. Empty list return when the filter matches to no variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceVariablesResponse
            list of direktiv variables

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.variables.gets_all_direktiv_variables_in_a_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_all_direktiv_variables_in_a_namespace(
            namespace, workflow_path=workflow_path, instance_id=instance_id, name=name, request_options=request_options
        )
        return _response.data

    async def creates_a_new_direktiv_variable(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        workflow_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceVariablesResponse:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        workflow_path : typing.Optional[str]
            (only when linking to a workflow) path string to a workflow file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceVariablesResponse
            data of the created direktiv variable

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.variables.creates_a_new_direktiv_variable(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_new_direktiv_variable(
            namespace,
            name=name,
            mime_type=mime_type,
            data=data,
            workflow_path=workflow_path,
            request_options=request_options,
        )
        return _response.data

    async def removes_multiple_direktiv_variables(
        self,
        namespace: str,
        *,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        ids : typing.Optional[str]
            Comma separated string of variables ids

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
            await client.variables.removes_multiple_direktiv_variables(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removes_multiple_direktiv_variables(
            namespace, ids=ids, request_options=request_options
        )
        return _response.data

    async def fetches_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceVariablesVariableIdResponse:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceVariablesVariableIdResponse
            data of the direktiv  variable

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.variables.fetches_a_direktiv_variable(
                namespace="namespace",
                variable_id="variableID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fetches_a_direktiv_variable(
            namespace, variable_id, request_options=request_options
        )
        return _response.data

    async def removes_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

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
            await client.variables.removes_a_direktiv_variable(
                namespace="namespace",
                variable_id="variableID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removes_a_direktiv_variable(
            namespace, variable_id, request_options=request_options
        )
        return _response.data

    async def updates_a_direktiv_variable(
        self,
        namespace: str,
        variable_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceVariablesVariableIdResponse:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceVariablesVariableIdResponse
            data of the updated direktiv variable

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.variables.updates_a_direktiv_variable(
                namespace="namespace",
                variable_id="variableID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updates_a_direktiv_variable(
            namespace, variable_id, name=name, mime_type=mime_type, data=data, request_options=request_options
        )
        return _response.data
