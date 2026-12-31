

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.role_binding_list_response import RoleBindingListResponse
from ..types.role_binding_response import RoleBindingResponse
from ..types.role_ref import RoleRef
from ..types.subject import Subject
from .raw_client import AsyncRawRoleBindingsClient, RawRoleBindingsClient


OMIT = typing.cast(typing.Any, ...)


class RoleBindingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoleBindingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoleBindingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoleBindingsClient
        """
        return self._raw_client

    def list_role_bindings(self, *, request_options: typing.Optional[RequestOptions] = None) -> RoleBindingListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.list_role_bindings()
        """
        _response = self._raw_client.list_role_bindings(request_options=request_options)
        return _response.data

    def create_role_binding(
        self,
        *,
        name: str,
        role_ref: RoleRef,
        subjects: typing.Sequence[Subject],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str

        role_ref : RoleRef

        subjects : typing.Sequence[Subject]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Created

        Examples
        --------
        from fern import FernApi, RoleRef, Subject

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.create_role_binding(
            name="name",
            role_ref=RoleRef(
                kind="kind",
                name="name",
            ),
            subjects=[
                Subject(
                    kind="kind",
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.create_role_binding(
            name=name,
            role_ref=role_ref,
            subjects=subjects,
            api_version=api_version,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    def create_role_binding_from_yaml(
        self, *, rolebinding: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        rolebinding : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.create_role_binding_from_yaml()
        """
        _response = self._raw_client.create_role_binding_from_yaml(
            rolebinding=rolebinding, request_options=request_options
        )
        return _response.data

    def get_role_binding(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.get_role_binding(
            name="name",
        )
        """
        _response = self._raw_client.get_role_binding(name, request_options=request_options)
        return _response.data

    def delete_role_binding(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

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
        )
        client.role_bindings.delete_role_binding(
            name="name",
        )
        """
        _response = self._raw_client.delete_role_binding(name, request_options=request_options)
        return _response.data

    def update_role_binding(
        self,
        name_: str,
        *,
        name: str,
        role_ref: RoleRef,
        subjects: typing.Sequence[Subject],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name_ : str
            RoleBinding name

        name : str

        role_ref : RoleRef

        subjects : typing.Sequence[Subject]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        from fern import FernApi, RoleRef, Subject

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.update_role_binding(
            name_="name",
            name="name",
            role_ref=RoleRef(
                kind="kind",
                name="name",
            ),
            subjects=[
                Subject(
                    kind="kind",
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.update_role_binding(
            name_,
            name=name,
            role_ref=role_ref,
            subjects=subjects,
            api_version=api_version,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    def update_role_binding_from_yaml(
        self,
        name: str,
        *,
        rolebinding: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

        rolebinding : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_bindings.update_role_binding_from_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_role_binding_from_yaml(
            name, rolebinding=rolebinding, request_options=request_options
        )
        return _response.data


class AsyncRoleBindingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoleBindingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoleBindingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoleBindingsClient
        """
        return self._raw_client

    async def list_role_bindings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleBindingListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.list_role_bindings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_role_bindings(request_options=request_options)
        return _response.data

    async def create_role_binding(
        self,
        *,
        name: str,
        role_ref: RoleRef,
        subjects: typing.Sequence[Subject],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str

        role_ref : RoleRef

        subjects : typing.Sequence[Subject]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoleRef, Subject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.create_role_binding(
                name="name",
                role_ref=RoleRef(
                    kind="kind",
                    name="name",
                ),
                subjects=[
                    Subject(
                        kind="kind",
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role_binding(
            name=name,
            role_ref=role_ref,
            subjects=subjects,
            api_version=api_version,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    async def create_role_binding_from_yaml(
        self, *, rolebinding: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        rolebinding : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.create_role_binding_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role_binding_from_yaml(
            rolebinding=rolebinding, request_options=request_options
        )
        return _response.data

    async def get_role_binding(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.get_role_binding(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_role_binding(name, request_options=request_options)
        return _response.data

    async def delete_role_binding(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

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
        )


        async def main() -> None:
            await client.role_bindings.delete_role_binding(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_role_binding(name, request_options=request_options)
        return _response.data

    async def update_role_binding(
        self,
        name_: str,
        *,
        name: str,
        role_ref: RoleRef,
        subjects: typing.Sequence[Subject],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name_ : str
            RoleBinding name

        name : str

        role_ref : RoleRef

        subjects : typing.Sequence[Subject]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoleRef, Subject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.update_role_binding(
                name_="name",
                name="name",
                role_ref=RoleRef(
                    kind="kind",
                    name="name",
                ),
                subjects=[
                    Subject(
                        kind="kind",
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role_binding(
            name_,
            name=name,
            role_ref=role_ref,
            subjects=subjects,
            api_version=api_version,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    async def update_role_binding_from_yaml(
        self,
        name: str,
        *,
        rolebinding: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleBindingResponse:
        """
        Parameters
        ----------
        name : str
            RoleBinding name

        rolebinding : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleBindingResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_bindings.update_role_binding_from_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role_binding_from_yaml(
            name, rolebinding=rolebinding, request_options=request_options
        )
        return _response.data
