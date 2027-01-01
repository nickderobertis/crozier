

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cache_profile import CacheProfile
from ..types.connector import Connector
from ..types.copyright import Copyright
from ..types.extension import Extension
from ..types.searchable_properties import SearchableProperties
from ..types.space import Space
from ..types.space_client_info import SpaceClientInfo
from ..types.space_license import SpaceLicense
from ..types.space_storage import SpaceStorage
from .raw_client import AsyncRawManageSpacesClient, RawManageSpacesClient


OMIT = typing.cast(typing.Any, ...)


class ManageSpacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageSpacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageSpacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageSpacesClient
        """
        return self._raw_client

    def get_spaces(
        self,
        *,
        content_updated_at: typing.Optional[str] = None,
        include_connectors: typing.Optional[bool] = None,
        include_rights: typing.Optional[bool] = None,
        owner: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Space]:
        """
        Lists the spaces, which the current authenticated user has access to.

        Parameters
        ----------
        content_updated_at : typing.Optional[str]
            Additional space filter which compares the space's contentUpdatedAt timestamp with the one specified in the query, resulting in a subset of spaces.
            The format should follow the specification below
              * ?contentUpdatedAt=timestamp

            The available operators are:
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than

        include_connectors : typing.Optional[bool]
            If set to _true_, the connectors for each space are included in the response.

        include_rights : typing.Optional[bool]
            If set to _true_, the access rights for each space are included in the response.

        owner : typing.Optional[str]
            Define the owner(s) of spaces to be shown in the response.
            Possible values are:

            * __me__ (_The default value;_ Show only the spaces being owned by the current user),
            * __(someOwnerId)__ (_Only for shared spaces:_ Explicitly only show spaces belonging to the specified user),
            * __others__ (Show only the spaces having been shared _excluding the own ones_),
            * __*__ (Show all spaces the current user has access to)

        tag : typing.Optional[str]
            Filter for spaces with the given tag.

        region : typing.Optional[str]
            Filter for spaces with the given region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Space]
            A list of spaces.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_spaces.get_spaces()
        """
        _response = self._raw_client.get_spaces(
            content_updated_at=content_updated_at,
            include_connectors=include_connectors,
            include_rights=include_rights,
            owner=owner,
            tag=tag,
            region=region,
            request_options=request_options,
        )
        return _response.data

    def post_space(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Space:
        """
        Creates a new space.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_spaces.post_space(
            title="My Demo Space",
            description="Description as markdown",
        )
        """
        _response = self._raw_client.post_space(
            id=id,
            title=title,
            description=description,
            owner=owner,
            shared=shared,
            read_only=read_only,
            copyright=copyright,
            license=license,
            storage=storage,
            extends=extends,
            client=client,
            packages=packages,
            cid=cid,
            created_at=created_at,
            updated_at=updated_at,
            cache_ttl=cache_ttl,
            content_updated_at=content_updated_at,
            searchable_properties=searchable_properties,
            volatility_at_last_content_update=volatility_at_last_content_update,
            volatility=volatility,
            rights=rights,
            auto_cache_profile=auto_cache_profile,
            listeners=listeners,
            processors=processors,
            versions_to_keep=versions_to_keep,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def get_space(self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Space:
        """
        Returns the space definition.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_spaces.get_space(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.get_space(space_id, request_options=request_options)
        return _response.data

    def delete_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Space]:
        """
        Deletes a space configuration. The data of the space may or may not be deleted, depending on the underlying storage provider.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Space]
            The space.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_spaces.delete_space(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.delete_space(space_id, request_options=request_options)
        return _response.data

    def patch_space(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Space:
        """
        Updates a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_spaces.patch_space(
            space_id="spaceId",
            title="My Demo Space",
            description="Description as markdown",
        )
        """
        _response = self._raw_client.patch_space(
            space_id,
            id=id,
            title=title,
            description=description,
            owner=owner,
            shared=shared,
            read_only=read_only,
            copyright=copyright,
            license=license,
            storage=storage,
            extends=extends,
            client=client,
            packages=packages,
            cid=cid,
            created_at=created_at,
            updated_at=updated_at,
            cache_ttl=cache_ttl,
            content_updated_at=content_updated_at,
            searchable_properties=searchable_properties,
            volatility_at_last_content_update=volatility_at_last_content_update,
            volatility=volatility,
            rights=rights,
            auto_cache_profile=auto_cache_profile,
            listeners=listeners,
            processors=processors,
            versions_to_keep=versions_to_keep,
            tags=tags,
            request_options=request_options,
        )
        return _response.data


class AsyncManageSpacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageSpacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageSpacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageSpacesClient
        """
        return self._raw_client

    async def get_spaces(
        self,
        *,
        content_updated_at: typing.Optional[str] = None,
        include_connectors: typing.Optional[bool] = None,
        include_rights: typing.Optional[bool] = None,
        owner: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Space]:
        """
        Lists the spaces, which the current authenticated user has access to.

        Parameters
        ----------
        content_updated_at : typing.Optional[str]
            Additional space filter which compares the space's contentUpdatedAt timestamp with the one specified in the query, resulting in a subset of spaces.
            The format should follow the specification below
              * ?contentUpdatedAt=timestamp

            The available operators are:
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than

        include_connectors : typing.Optional[bool]
            If set to _true_, the connectors for each space are included in the response.

        include_rights : typing.Optional[bool]
            If set to _true_, the access rights for each space are included in the response.

        owner : typing.Optional[str]
            Define the owner(s) of spaces to be shown in the response.
            Possible values are:

            * __me__ (_The default value;_ Show only the spaces being owned by the current user),
            * __(someOwnerId)__ (_Only for shared spaces:_ Explicitly only show spaces belonging to the specified user),
            * __others__ (Show only the spaces having been shared _excluding the own ones_),
            * __*__ (Show all spaces the current user has access to)

        tag : typing.Optional[str]
            Filter for spaces with the given tag.

        region : typing.Optional[str]
            Filter for spaces with the given region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Space]
            A list of spaces.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_spaces.get_spaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spaces(
            content_updated_at=content_updated_at,
            include_connectors=include_connectors,
            include_rights=include_rights,
            owner=owner,
            tag=tag,
            region=region,
            request_options=request_options,
        )
        return _response.data

    async def post_space(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Space:
        """
        Creates a new space.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_spaces.post_space(
                title="My Demo Space",
                description="Description as markdown",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_space(
            id=id,
            title=title,
            description=description,
            owner=owner,
            shared=shared,
            read_only=read_only,
            copyright=copyright,
            license=license,
            storage=storage,
            extends=extends,
            client=client,
            packages=packages,
            cid=cid,
            created_at=created_at,
            updated_at=updated_at,
            cache_ttl=cache_ttl,
            content_updated_at=content_updated_at,
            searchable_properties=searchable_properties,
            volatility_at_last_content_update=volatility_at_last_content_update,
            volatility=volatility,
            rights=rights,
            auto_cache_profile=auto_cache_profile,
            listeners=listeners,
            processors=processors,
            versions_to_keep=versions_to_keep,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def get_space(self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Space:
        """
        Returns the space definition.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_spaces.get_space(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_space(space_id, request_options=request_options)
        return _response.data

    async def delete_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Space]:
        """
        Deletes a space configuration. The data of the space may or may not be deleted, depending on the underlying storage provider.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Space]
            The space.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_spaces.delete_space(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_space(space_id, request_options=request_options)
        return _response.data

    async def patch_space(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Space:
        """
        Updates a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Space
            The space.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_spaces.patch_space(
                space_id="spaceId",
                title="My Demo Space",
                description="Description as markdown",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_space(
            space_id,
            id=id,
            title=title,
            description=description,
            owner=owner,
            shared=shared,
            read_only=read_only,
            copyright=copyright,
            license=license,
            storage=storage,
            extends=extends,
            client=client,
            packages=packages,
            cid=cid,
            created_at=created_at,
            updated_at=updated_at,
            cache_ttl=cache_ttl,
            content_updated_at=content_updated_at,
            searchable_properties=searchable_properties,
            volatility_at_last_content_update=volatility_at_last_content_update,
            volatility=volatility,
            rights=rights,
            auto_cache_profile=auto_cache_profile,
            listeners=listeners,
            processors=processors,
            versions_to_keep=versions_to_keep,
            tags=tags,
            request_options=request_options,
        )
        return _response.data
