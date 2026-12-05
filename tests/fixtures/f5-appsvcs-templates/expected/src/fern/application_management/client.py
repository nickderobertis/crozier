

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fast_application_delete_response import FastApplicationDeleteResponse
from ..types.fast_application_list import FastApplicationList
from ..types.fast_application_rendered_response import FastApplicationRenderedResponse
from ..types.fast_application_request import FastApplicationRequest
from ..types.fast_application_response import FastApplicationResponse
from ..types.fast_as3app import FastAs3App
from ..types.parameters_definition import ParametersDefinition
from .raw_client import AsyncRawApplicationManagementClient, RawApplicationManagementClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationManagementClient
        """
        return self._raw_client

    def get_fast_applications(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastApplicationList:
        """
        Responds with a list of Applications that are currently deployed in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationList
            List of FAST Applications.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_management.get_fast_applications()
        """
        _response = self._raw_client.get_fast_applications(request_options=request_options)
        return _response.data

    def post_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationResponse:
        """
        This is the main method to deploy a templated Application. The parameters posted will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        from fern import FastApplicationDefinition, FernApi

        client = FernApi()
        client.application_management.post_fast_applications(
            request=[
                FastApplicationDefinition(
                    name="examples/simple_udp_defaults",
                    parameters={"key": "value"},
                    allow_overwrite=True,
                )
            ],
        )
        """
        _response = self._raw_client.post_fast_applications(request=request, request_options=request_options)
        return _response.data

    def put_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationResponse:
        """
        This is method to deploy a templated Application. This will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        from fern import FastApplicationDefinition, FernApi

        client = FernApi()
        client.application_management.put_fast_applications(
            request=[
                FastApplicationDefinition(
                    name="examples/simple_udp_defaults",
                    parameters={"key": "value"},
                    allow_overwrite=True,
                )
            ],
        )
        """
        _response = self._raw_client.put_fast_applications(request=request, request_options=request_options)
        return _response.data

    def delete_fast_applications(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationDeleteResponse:
        """
        Delete multiple FAST managed Applications (all if no body is provided).

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationDeleteResponse
            Delete job submitted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_management.delete_fast_applications(
            request=["tenant/app"],
        )
        """
        _response = self._raw_client.delete_fast_applications(request=request, request_options=request_options)
        return _response.data

    def get_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastAs3App:
        """
        Fetches the AS3 Application class for the given FAST Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastAs3App
            The specified Application.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_management.get_fast_application(
            tenant_name="tenantName",
            app_name="appName",
        )
        """
        _response = self._raw_client.get_fast_application(tenant_name, app_name, request_options=request_options)
        return _response.data

    def delete_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationDeleteResponse:
        """
        Delete an individual Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationDeleteResponse
            The Application was deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_management.delete_fast_application(
            tenant_name="tenantName",
            app_name="appName",
        )
        """
        _response = self._raw_client.delete_fast_application(tenant_name, app_name, request_options=request_options)
        return _response.data

    def update_fast_application(
        self,
        tenant_name: str,
        app_name: str,
        *,
        parameters: ParametersDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FastApplicationResponse:
        """
        Update an existing, deployed FAST Application with the supplied parameters. Existing parameter values from the deployed Application will be used as defaults for any missing parameter values.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        parameters : ParametersDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.application_management.update_fast_application(
            tenant_name="tenantName",
            app_name="appName",
            parameters={
                "tenant": "foo",
                "application": "bar",
                "virtualAddress": "192.0.2.11",
            },
        )
        """
        _response = self._raw_client.update_fast_application(
            tenant_name, app_name, parameters=parameters, request_options=request_options
        )
        return _response.data

    def post_fast_render(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationRenderedResponse:
        """
        Render Application Templates without posting them to AS3 NOTE - The rendered Template results are not stitched with other AS3 Applications on the box. In other words, posting these results to AS3 directly can result in data loss.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationRenderedResponse
            The rendered Templates as an array of JSON objects

        Examples
        --------
        from fern import FastApplicationDefinition, FernApi

        client = FernApi()
        client.application_management.post_fast_render(
            request=[
                FastApplicationDefinition(
                    name="examples/simple_udp_defaults",
                    parameters={"key": "value"},
                    allow_overwrite=True,
                )
            ],
        )
        """
        _response = self._raw_client.post_fast_render(request=request, request_options=request_options)
        return _response.data


class AsyncApplicationManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationManagementClient
        """
        return self._raw_client

    async def get_fast_applications(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationList:
        """
        Responds with a list of Applications that are currently deployed in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationList
            List of FAST Applications.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.get_fast_applications()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_applications(request_options=request_options)
        return _response.data

    async def post_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationResponse:
        """
        This is the main method to deploy a templated Application. The parameters posted will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FastApplicationDefinition

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.post_fast_applications(
                request=[
                    FastApplicationDefinition(
                        name="examples/simple_udp_defaults",
                        parameters={"key": "value"},
                        allow_overwrite=True,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_fast_applications(request=request, request_options=request_options)
        return _response.data

    async def put_fast_applications(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationResponse:
        """
        This is method to deploy a templated Application. This will be used to render a Template, and that Template will get posted to AS3. The call to AS3 may be async, so this endpoint must also be async. A Task will be returned upon successful parameter submission that can track the progress of the deployment.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FastApplicationDefinition

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.put_fast_applications(
                request=[
                    FastApplicationDefinition(
                        name="examples/simple_udp_defaults",
                        parameters={"key": "value"},
                        allow_overwrite=True,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_fast_applications(request=request, request_options=request_options)
        return _response.data

    async def delete_fast_applications(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationDeleteResponse:
        """
        Delete multiple FAST managed Applications (all if no body is provided).

        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationDeleteResponse
            Delete job submitted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.delete_fast_applications(
                request=["tenant/app"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_fast_applications(request=request, request_options=request_options)
        return _response.data

    async def get_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastAs3App:
        """
        Fetches the AS3 Application class for the given FAST Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastAs3App
            The specified Application.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.get_fast_application(
                tenant_name="tenantName",
                app_name="appName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_application(tenant_name, app_name, request_options=request_options)
        return _response.data

    async def delete_fast_application(
        self, tenant_name: str, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationDeleteResponse:
        """
        Delete an individual Application.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationDeleteResponse
            The Application was deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.delete_fast_application(
                tenant_name="tenantName",
                app_name="appName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_fast_application(
            tenant_name, app_name, request_options=request_options
        )
        return _response.data

    async def update_fast_application(
        self,
        tenant_name: str,
        app_name: str,
        *,
        parameters: ParametersDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FastApplicationResponse:
        """
        Update an existing, deployed FAST Application with the supplied parameters. Existing parameter values from the deployed Application will be used as defaults for any missing parameter values.

        Parameters
        ----------
        tenant_name : str
            The tenant the app belongs to.

        app_name : str
            The name of the app to retrieve.

        parameters : ParametersDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationResponse
            Template Job Submitted Successfully, check the provided Task ID to get the status of the deployment.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.update_fast_application(
                tenant_name="tenantName",
                app_name="appName",
                parameters={
                    "tenant": "foo",
                    "application": "bar",
                    "virtualAddress": "192.0.2.11",
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_fast_application(
            tenant_name, app_name, parameters=parameters, request_options=request_options
        )
        return _response.data

    async def post_fast_render(
        self, *, request: FastApplicationRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastApplicationRenderedResponse:
        """
        Render Application Templates without posting them to AS3 NOTE - The rendered Template results are not stitched with other AS3 Applications on the box. In other words, posting these results to AS3 directly can result in data loss.

        Parameters
        ----------
        request : FastApplicationRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastApplicationRenderedResponse
            The rendered Templates as an array of JSON objects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FastApplicationDefinition

        client = AsyncFernApi()


        async def main() -> None:
            await client.application_management.post_fast_render(
                request=[
                    FastApplicationDefinition(
                        name="examples/simple_udp_defaults",
                        parameters={"key": "value"},
                        allow_overwrite=True,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_fast_render(request=request, request_options=request_options)
        return _response.data
