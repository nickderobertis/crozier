

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.branch import Branch
from .raw_client import AsyncRawManageBranchesClient, RawManageBranchesClient


OMIT = typing.cast(typing.Any, ...)


class ManageBranchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageBranchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageBranchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageBranchesClient
        """
        return self._raw_client

    def get_branches(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Branch]:
        """
        Lists the branches of the specified space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Branch]
            A list of branches.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.get_branches(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.get_branches(space_id, request_options=request_options)
        return _response.data

    def post_branch(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        base_ref: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Create a branch, which points to a version of the space or to a version of another branch.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The branch ID. It must be unique per space.

        base_ref : typing.Optional[str]
            The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:

            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`

            The "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.

            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.post_branch(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.post_branch(space_id, id=id, base_ref=base_ref, request_options=request_options)
        return _response.data

    def get_branch(
        self, space_id: str, branch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Branch:
        """
        Get Branch by ID for the specified space

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.get_branch(
            space_id="spaceId",
            branch_id="branchId",
        )
        """
        _response = self._raw_client.get_branch(space_id, branch_id, request_options=request_options)
        return _response.data

    def exec_branch_operation(
        self,
        space_id: str,
        branch_id: str,
        *,
        type: str,
        target_branch_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Execute an operation on the specified branch. Supported operation types are:

        - Merge

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        type : str
            The type is: `Merge`

        target_branch_id : typing.Optional[str]
            The ID of the branch into which to merge this branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.exec_branch_operation(
            space_id="spaceId",
            branch_id="branchId",
            type="Merge",
            target_branch_id="main",
        )
        """
        _response = self._raw_client.exec_branch_operation(
            space_id, branch_id, type=type, target_branch_id=target_branch_id, request_options=request_options
        )
        return _response.data

    def delete_branch(
        self, space_id: str, branch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Branch:
        """
        Deletes a branch.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.delete_branch(
            space_id="spaceId",
            branch_id="branchId",
        )
        """
        _response = self._raw_client.delete_branch(space_id, branch_id, request_options=request_options)
        return _response.data

    def patch_branch(
        self,
        space_id: str,
        branch_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        base_ref: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Update the ID or the baseRef of a branch. Changing the base reference of a branch performs a "rebase"-operation. Under some circumstances such an operation can take a bit longer than usual, in that case a special response will be sent which contains a token to check the status of the operation.
        Depending on the content of the branch, there can be conflicts during a "rebase"-operation. In that case the response will be a conflict-response which contains a description of the occurred conflicts. These conflicts then have to be solved in order to continue with the "rebase"-operation.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        id : typing.Optional[str]
            The branch ID. It must be unique per space.

        base_ref : typing.Optional[str]
            The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:

            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`

            The "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.

            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_branches.patch_branch(
            space_id="spaceId",
            branch_id="branchId",
        )
        """
        _response = self._raw_client.patch_branch(
            space_id, branch_id, id=id, base_ref=base_ref, request_options=request_options
        )
        return _response.data


class AsyncManageBranchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageBranchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageBranchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageBranchesClient
        """
        return self._raw_client

    async def get_branches(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Branch]:
        """
        Lists the branches of the specified space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Branch]
            A list of branches.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.get_branches(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_branches(space_id, request_options=request_options)
        return _response.data

    async def post_branch(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        base_ref: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Create a branch, which points to a version of the space or to a version of another branch.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The branch ID. It must be unique per space.

        base_ref : typing.Optional[str]
            The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:

            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`

            The "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.

            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.post_branch(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_branch(
            space_id, id=id, base_ref=base_ref, request_options=request_options
        )
        return _response.data

    async def get_branch(
        self, space_id: str, branch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Branch:
        """
        Get Branch by ID for the specified space

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.get_branch(
                space_id="spaceId",
                branch_id="branchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_branch(space_id, branch_id, request_options=request_options)
        return _response.data

    async def exec_branch_operation(
        self,
        space_id: str,
        branch_id: str,
        *,
        type: str,
        target_branch_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Execute an operation on the specified branch. Supported operation types are:

        - Merge

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        type : str
            The type is: `Merge`

        target_branch_id : typing.Optional[str]
            The ID of the branch into which to merge this branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.exec_branch_operation(
                space_id="spaceId",
                branch_id="branchId",
                type="Merge",
                target_branch_id="main",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.exec_branch_operation(
            space_id, branch_id, type=type, target_branch_id=target_branch_id, request_options=request_options
        )
        return _response.data

    async def delete_branch(
        self, space_id: str, branch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Branch:
        """
        Deletes a branch.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.delete_branch(
                space_id="spaceId",
                branch_id="branchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_branch(space_id, branch_id, request_options=request_options)
        return _response.data

    async def patch_branch(
        self,
        space_id: str,
        branch_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        base_ref: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Branch:
        """
        Update the ID or the baseRef of a branch. Changing the base reference of a branch performs a "rebase"-operation. Under some circumstances such an operation can take a bit longer than usual, in that case a special response will be sent which contains a token to check the status of the operation.
        Depending on the content of the branch, there can be conflicts during a "rebase"-operation. In that case the response will be a conflict-response which contains a description of the occurred conflicts. These conflicts then have to be solved in order to continue with the "rebase"-operation.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        branch_id : str
            The unique identifier of the branch.

        id : typing.Optional[str]
            The branch ID. It must be unique per space.

        base_ref : typing.Optional[str]
            The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:

            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`

            The "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.

            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Branch
            A branch response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_branches.patch_branch(
                space_id="spaceId",
                branch_id="branchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_branch(
            space_id, branch_id, id=id, base_ref=base_ref, request_options=request_options
        )
        return _response.data
