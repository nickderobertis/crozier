

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class import (
    PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
)
from ..types.page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class import (
    PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
)
from ..types.registered_function_job_collection import RegisteredFunctionJobCollection
from .raw_client import AsyncRawFunctionsClient, RawFunctionsClient
from .types.get_function_inputschema_v0functions_function_id_input_schema_get_response import (
    GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse,
)
from .types.get_function_outputschema_v0functions_function_id_output_schema_get_response import (
    GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse,
)
from .types.get_function_v0functions_function_id_get_response import GetFunctionV0FunctionsFunctionIdGetResponse
from .types.map_function_v0functions_function_id_map_post_request_x_simcore_parent_node_id import (
    MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
)
from .types.map_function_v0functions_function_id_map_post_request_x_simcore_parent_project_uuid import (
    MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
)
from .types.register_function_v0functions_post_request import RegisterFunctionV0FunctionsPostRequest
from .types.register_function_v0functions_post_response import RegisterFunctionV0FunctionsPostResponse
from .types.run_function_v0functions_function_id_run_post_request_x_simcore_parent_node_id import (
    RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
)
from .types.run_function_v0functions_function_id_run_post_request_x_simcore_parent_project_uuid import (
    RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
)
from .types.run_function_v0functions_function_id_run_post_response import (
    RunFunctionV0FunctionsFunctionIdRunPostResponse,
)
from .types.update_function_description_v0functions_function_id_description_patch_response import (
    UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse,
)
from .types.update_function_title_v0functions_function_id_title_patch_response import (
    UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse,
)


OMIT = typing.cast(typing.Any, ...)


class FunctionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFunctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFunctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFunctionsClient
        """
        return self._raw_client

    def list_functions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        List functions

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.list_functions()
        """
        _response = self._raw_client.list_functions(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    def register_function(
        self,
        *,
        request: RegisterFunctionV0FunctionsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterFunctionV0FunctionsPostResponse:
        """
        Create function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionV0FunctionsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterFunctionV0FunctionsPostResponse
            Successful Response

        Examples
        --------
        from fern.functions import RegisterFunctionV0FunctionsPostRequest_Project

        from fern import (
            FernApi,
            ProjectFunctionInputSchema_ApplicationSchemaJson,
            ProjectFunctionOutputSchema_ApplicationSchemaJson,
        )

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.register_function(
            request=RegisterFunctionV0FunctionsPostRequest_Project(
                input_schema=ProjectFunctionInputSchema_ApplicationSchemaJson(),
                output_schema=ProjectFunctionOutputSchema_ApplicationSchemaJson(),
                project_id="project_id",
            ),
        )
        """
        _response = self._raw_client.register_function(request=request, request_options=request_options)
        return _response.data

    def get_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionV0FunctionsFunctionIdGetResponse:
        """
        Get function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionV0FunctionsFunctionIdGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.get_function(
            function_id="function_id",
        )
        """
        _response = self._raw_client.get_function(function_id, request_options=request_options)
        return _response.data

    def delete_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.delete_function(
            function_id="function_id",
        )
        """
        _response = self._raw_client.delete_function(function_id, request_options=request_options)
        return _response.data

    def list_function_jobs_for_functionid(
        self,
        function_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        List function jobs for a function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.list_function_jobs_for_functionid(
            function_id="function_id",
        )
        """
        _response = self._raw_client.list_function_jobs_for_functionid(
            function_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def update_function_title(
        self, function_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        title : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.update_function_title(
            function_id="function_id",
            title="title",
        )
        """
        _response = self._raw_client.update_function_title(function_id, title=title, request_options=request_options)
        return _response.data

    def update_function_description(
        self, function_id: str, *, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.update_function_description(
            function_id="function_id",
            description="description",
        )
        """
        _response = self._raw_client.update_function_description(
            function_id, description=description, request_options=request_options
        )
        return _response.data

    def get_function_inputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse:
        """
        Get function input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.get_function_inputschema(
            function_id="function_id",
        )
        """
        _response = self._raw_client.get_function_inputschema(function_id, request_options=request_options)
        return _response.data

    def get_function_outputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse:
        """
        Get function output schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.get_function_outputschema(
            function_id="function_id",
        )
        """
        _response = self._raw_client.get_function_outputschema(function_id, request_options=request_options)
        return _response.data

    def validate_function_inputs(
        self,
        function_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Any]:
        """
        Validate inputs against the function's input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.validate_function_inputs(
            function_id="function_id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.validate_function_inputs(
            function_id, request=request, request_options=request_options
        )
        return _response.data

    def run_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunFunctionV0FunctionsFunctionIdRunPostResponse:
        """
        Run function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunFunctionV0FunctionsFunctionIdRunPostResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.run_function(
            function_id="function_id",
            simcore_parent_project_uuid="null",
            simcore_parent_node_id="null",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.run_function(
            function_id,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def map_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
        request: typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisteredFunctionJobCollection:
        """
        Map function over input parameters

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId

        request : typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.functions.map_function(
            function_id="function_id",
            simcore_parent_project_uuid="null",
            simcore_parent_node_id="null",
            request=[],
        )
        """
        _response = self._raw_client.map_function(
            function_id,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request=request,
            request_options=request_options,
        )
        return _response.data


class AsyncFunctionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFunctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFunctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFunctionsClient
        """
        return self._raw_client

    async def list_functions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        List functions

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.list_functions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_functions(limit=limit, offset=offset, request_options=request_options)
        return _response.data

    async def register_function(
        self,
        *,
        request: RegisterFunctionV0FunctionsPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisterFunctionV0FunctionsPostResponse:
        """
        Create function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        request : RegisterFunctionV0FunctionsPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterFunctionV0FunctionsPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.functions import RegisterFunctionV0FunctionsPostRequest_Project

        from fern import (
            AsyncFernApi,
            ProjectFunctionInputSchema_ApplicationSchemaJson,
            ProjectFunctionOutputSchema_ApplicationSchemaJson,
        )

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.register_function(
                request=RegisterFunctionV0FunctionsPostRequest_Project(
                    input_schema=ProjectFunctionInputSchema_ApplicationSchemaJson(),
                    output_schema=ProjectFunctionOutputSchema_ApplicationSchemaJson(),
                    project_id="project_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_function(request=request, request_options=request_options)
        return _response.data

    async def get_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionV0FunctionsFunctionIdGetResponse:
        """
        Get function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionV0FunctionsFunctionIdGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.get_function(
                function_id="function_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function(function_id, request_options=request_options)
        return _response.data

    async def delete_function(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete function

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.delete_function(
                function_id="function_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_function(function_id, request_options=request_options)
        return _response.data

    async def list_function_jobs_for_functionid(
        self,
        function_id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass:
        """
        List function jobs for a function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.list_function_jobs_for_functionid(
                function_id="function_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_function_jobs_for_functionid(
            function_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def update_function_title(
        self, function_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        title : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFunctionTitleV0FunctionsFunctionIdTitlePatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.update_function_title(
                function_id="function_id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_function_title(
            function_id, title=title, request_options=request_options
        )
        return _response.data

    async def update_function_description(
        self, function_id: str, *, description: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse:
        """
        Update function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        description : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.update_function_description(
                function_id="function_id",
                description="description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_function_description(
            function_id, description=description, request_options=request_options
        )
        return _response.data

    async def get_function_inputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse:
        """
        Get function input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionInputschemaV0FunctionsFunctionIdInputSchemaGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.get_function_inputschema(
                function_id="function_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function_inputschema(function_id, request_options=request_options)
        return _response.data

    async def get_function_outputschema(
        self, function_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse:
        """
        Get function output schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFunctionOutputschemaV0FunctionsFunctionIdOutputSchemaGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.get_function_outputschema(
                function_id="function_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_function_outputschema(function_id, request_options=request_options)
        return _response.data

    async def validate_function_inputs(
        self,
        function_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Any]:
        """
        Validate inputs against the function's input schema

        New in *version 0.8.0*

        Parameters
        ----------
        function_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.validate_function_inputs(
                function_id="function_id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_function_inputs(
            function_id, request=request, request_options=request_options
        )
        return _response.data

    async def run_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunFunctionV0FunctionsFunctionIdRunPostResponse:
        """
        Run function

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentNodeId

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunFunctionV0FunctionsFunctionIdRunPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.run_function(
                function_id="function_id",
                simcore_parent_project_uuid="null",
                simcore_parent_node_id="null",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_function(
            function_id,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def map_function(
        self,
        function_id: str,
        *,
        simcore_parent_project_uuid: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid,
        simcore_parent_node_id: MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId,
        request: typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegisteredFunctionJobCollection:
        """
        Map function over input parameters

        New in *version 0.8.0*

        Added in *version 0.9.0*: add `created_at` field in the registered function-related objects

        Parameters
        ----------
        function_id : str

        simcore_parent_project_uuid : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuid

        simcore_parent_node_id : MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentNodeId

        request : typing.Sequence[typing.Optional[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisteredFunctionJobCollection
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.functions.map_function(
                function_id="function_id",
                simcore_parent_project_uuid="null",
                simcore_parent_node_id="null",
                request=[],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.map_function(
            function_id,
            simcore_parent_project_uuid=simcore_parent_project_uuid,
            simcore_parent_node_id=simcore_parent_node_id,
            request=request,
            request_options=request_options,
        )
        return _response.data
