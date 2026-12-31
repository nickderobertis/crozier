

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.changeset_statistics_response import ChangesetStatisticsResponse
from .raw_client import AsyncRawManageChangesetsClient, RawManageChangesetsClient


class ManageChangesetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageChangesetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageChangesetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageChangesetsClient
        """
        return self._raw_client

    def get_changesets(
        self,
        space_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        author: typing.Optional[str] = None,
        start_time: typing.Optional[int] = None,
        end_time: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieves a subset of existing Changesets from the space's history.
        The subset can be defined either by a "startVersion" and an "endVersion"
        or by providing a version ref that references a version range of
        a specific branch: e.g., "main:5..6" or "myBranch:0..HEAD".


        The version range can be specified using the `versionRef` query-parameter as follows:
        `<start>..<end>`

        Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
        (inclusive).


        Each successful write transaction to the space is stored as one single Changeset,
        which can contain modifications applied to one or more features.


        The response payload may be split in multiple pages. The next page token is written in the
        property 'nextPageToken', which then can be used to retrieve the next page using the
        'pageToken' parameter on the next call.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        start_version : typing.Optional[int]
            `[Deprecated]` Please define the version range using the versionRef query parameter.


            Defines the start of the version-range [version >= startVersion].

        end_version : typing.Optional[int]
            `[Deprecated]` Please define the version range using the versionRef query parameter.


            Defines the end of the version-range [version <= endVersion].

        page_token : typing.Optional[str]
            The page token where the iteration continues.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        author : typing.Optional[str]
            Filter the results per author.

        start_time : typing.Optional[int]
            Filter changesets by creation time. Start time in milliseconds since the UNIX epoch (exclusive).

        end_time : typing.Optional[int]
            Filter changesets by creation time. End time in milliseconds since the UNIX epoch (inclusive).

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
        client.manage_changesets.get_changesets(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.get_changesets(
            space_id,
            version_ref=version_ref,
            start_version=start_version,
            end_version=end_version,
            page_token=page_token,
            limit=limit,
            author=author,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

    def delete_changesets(
        self, space_id: str, *, version: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes one or more Changesets which are older than the specified version. The query parameter "version" must be an integer, bigger than 0 and the comparator must be one of the below list:
          - <
          - =lt=


        Example: To remove changesets older than version number 10, a DELETE /spaces/{spaceId}/changesets?version=lt=10 could be executed.

        The service will begin the process to remove the versions from version 9 until the version 0. During the deletion process, newer versions can be created and won't be affected.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version : str
            The query parameter used to specify the versions to be deleted. The value must be an integer, bigger than 1, and the comparator should be one of the below list:
              - <
              - =lt=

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
        client.manage_changesets.delete_changesets(
            space_id="spaceId",
            version="version",
        )
        """
        _response = self._raw_client.delete_changesets(space_id, version=version, request_options=request_options)
        return _response.data

    def get_changeset(
        self,
        space_id: str,
        version: str,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieves one Changeset from the space by version.
        Each successful write transaction to the space is stored as one single Changeset, which can contain modifications applied to one or more features.
        The response payload may be split in multiple pages, next page is written in the property 'nextPageToken', which then, can be retrieved by using the 'pageToken' parameter.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version : str
            The version of a Changeset.

        page_token : typing.Optional[str]
            The page token where the iteration continues.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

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
        client.manage_changesets.get_changeset(
            space_id="spaceId",
            version="version",
        )
        """
        _response = self._raw_client.get_changeset(
            space_id, version, page_token=page_token, limit=limit, request_options=request_options
        )
        return _response.data

    def get_changeset_statistics(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangesetStatisticsResponse:
        """
        NOTE: This endpoint is <b>deprecated</b>. Use <code>/spaces/{spaceId}/statistics</code> instead to gather information about the min / max version of a space.<br /><br /> Returns statistics about changesets.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangesetStatisticsResponse
            Statistical information about a Changesets.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_changesets.get_changeset_statistics(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.get_changeset_statistics(space_id, request_options=request_options)
        return _response.data


class AsyncManageChangesetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageChangesetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageChangesetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageChangesetsClient
        """
        return self._raw_client

    async def get_changesets(
        self,
        space_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        author: typing.Optional[str] = None,
        start_time: typing.Optional[int] = None,
        end_time: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieves a subset of existing Changesets from the space's history.
        The subset can be defined either by a "startVersion" and an "endVersion"
        or by providing a version ref that references a version range of
        a specific branch: e.g., "main:5..6" or "myBranch:0..HEAD".


        The version range can be specified using the `versionRef` query-parameter as follows:
        `<start>..<end>`

        Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
        (inclusive).


        Each successful write transaction to the space is stored as one single Changeset,
        which can contain modifications applied to one or more features.


        The response payload may be split in multiple pages. The next page token is written in the
        property 'nextPageToken', which then can be used to retrieve the next page using the
        'pageToken' parameter on the next call.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        start_version : typing.Optional[int]
            `[Deprecated]` Please define the version range using the versionRef query parameter.


            Defines the start of the version-range [version >= startVersion].

        end_version : typing.Optional[int]
            `[Deprecated]` Please define the version range using the versionRef query parameter.


            Defines the end of the version-range [version <= endVersion].

        page_token : typing.Optional[str]
            The page token where the iteration continues.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

        author : typing.Optional[str]
            Filter the results per author.

        start_time : typing.Optional[int]
            Filter changesets by creation time. Start time in milliseconds since the UNIX epoch (exclusive).

        end_time : typing.Optional[int]
            Filter changesets by creation time. End time in milliseconds since the UNIX epoch (inclusive).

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
            await client.manage_changesets.get_changesets(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changesets(
            space_id,
            version_ref=version_ref,
            start_version=start_version,
            end_version=end_version,
            page_token=page_token,
            limit=limit,
            author=author,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

    async def delete_changesets(
        self, space_id: str, *, version: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes one or more Changesets which are older than the specified version. The query parameter "version" must be an integer, bigger than 0 and the comparator must be one of the below list:
          - <
          - =lt=


        Example: To remove changesets older than version number 10, a DELETE /spaces/{spaceId}/changesets?version=lt=10 could be executed.

        The service will begin the process to remove the versions from version 9 until the version 0. During the deletion process, newer versions can be created and won't be affected.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version : str
            The query parameter used to specify the versions to be deleted. The value must be an integer, bigger than 1, and the comparator should be one of the below list:
              - <
              - =lt=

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
            await client.manage_changesets.delete_changesets(
                space_id="spaceId",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_changesets(space_id, version=version, request_options=request_options)
        return _response.data

    async def get_changeset(
        self,
        space_id: str,
        version: str,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieves one Changeset from the space by version.
        Each successful write transaction to the space is stored as one single Changeset, which can contain modifications applied to one or more features.
        The response payload may be split in multiple pages, next page is written in the property 'nextPageToken', which then, can be retrieved by using the 'pageToken' parameter.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version : str
            The version of a Changeset.

        page_token : typing.Optional[str]
            The page token where the iteration continues.

        limit : typing.Optional[int]
            The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.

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
            await client.manage_changesets.get_changeset(
                space_id="spaceId",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changeset(
            space_id, version, page_token=page_token, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_changeset_statistics(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangesetStatisticsResponse:
        """
        NOTE: This endpoint is <b>deprecated</b>. Use <code>/spaces/{spaceId}/statistics</code> instead to gather information about the min / max version of a space.<br /><br /> Returns statistics about changesets.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangesetStatisticsResponse
            Statistical information about a Changesets.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_changesets.get_changeset_statistics(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changeset_statistics(space_id, request_options=request_options)
        return _response.data
