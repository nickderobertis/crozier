

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.feature import Feature
from ..types.feature_environment import FeatureEnvironment
from ..types.feature_variable import FeatureVariable
from ..types.feature_variable_update import FeatureVariableUpdate
from .raw_client import AsyncRawFeaturesClient, RawFeaturesClient


OMIT = typing.cast(typing.Any, ...)


class FeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFeaturesClient
        """
        return self._raw_client

    def list_features(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Feature]:
        """
        Get all of the Features that have been created in a given Project. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Features

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Feature]
            Return all Features in a specified Project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.features.list_features(
            project_id=1,
        )
        """
        _response = self._raw_client.list_features(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_feature(
        self,
        *,
        key: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariable]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Create a Feature

        Parameters
        ----------
        key : str
            Unique string identifier for this Feature within the Project

        project_id : int
            The ID of the Project this Feature belongs to

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        created : typing.Optional[dt.datetime]
            Time when the Feature was created

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key

        id : typing.Optional[int]
            The ID of this Feature

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariable]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully created the Feature

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.features.create_feature(
            key="new_checkout_page",
            project_id=1,
        )
        """
        _response = self._raw_client.create_feature(
            key=key,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            environments=environments,
            id=id,
            last_modified=last_modified,
            name=name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data

    def get_feature(self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Feature:
        """
        Get metadata for a single Feature. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully retrieved the Feature

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.features.get_feature(
            feature_id=1,
        )
        """
        _response = self._raw_client.get_feature(feature_id, request_options=request_options)
        return _response.data

    def delete_feature(self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive a Feature

        Parameters
        ----------
        feature_id : int
            The ID of the Feature you'd like to archive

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
        client.features.delete_feature(
            feature_id=1,
        )
        """
        _response = self._raw_client.delete_feature(feature_id, request_options=request_options)
        return _response.data

    def update_feature(
        self,
        feature_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariableUpdate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Update a Feature by ID

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key.

        key : typing.Optional[str]
            Unique string identifier for this Feature within the Project

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariableUpdate]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully updated the Feature

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.features.update_feature(
            feature_id=1,
        )
        """
        _response = self._raw_client.update_feature(
            feature_id,
            archived=archived,
            description=description,
            environments=environments,
            key=key,
            name=name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data


class AsyncFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFeaturesClient
        """
        return self._raw_client

    async def list_features(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Feature]:
        """
        Get all of the Features that have been created in a given Project. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Features

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Feature]
            Return all Features in a specified Project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.features.list_features(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_features(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_feature(
        self,
        *,
        key: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariable]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Create a Feature

        Parameters
        ----------
        key : str
            Unique string identifier for this Feature within the Project

        project_id : int
            The ID of the Project this Feature belongs to

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        created : typing.Optional[dt.datetime]
            Time when the Feature was created

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key

        id : typing.Optional[int]
            The ID of this Feature

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariable]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully created the Feature

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.features.create_feature(
                key="new_checkout_page",
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_feature(
            key=key,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            environments=environments,
            id=id,
            last_modified=last_modified,
            name=name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data

    async def get_feature(self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Feature:
        """
        Get metadata for a single Feature. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully retrieved the Feature

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.features.get_feature(
                feature_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_feature(feature_id, request_options=request_options)
        return _response.data

    async def delete_feature(self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive a Feature

        Parameters
        ----------
        feature_id : int
            The ID of the Feature you'd like to archive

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
            await client.features.delete_feature(
                feature_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_feature(feature_id, request_options=request_options)
        return _response.data

    async def update_feature(
        self,
        feature_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariableUpdate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Update a Feature by ID

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key.

        key : typing.Optional[str]
            Unique string identifier for this Feature within the Project

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariableUpdate]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            Successfully updated the Feature

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.features.update_feature(
                feature_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_feature(
            feature_id,
            archived=archived,
            description=description,
            environments=environments,
            key=key,
            name=name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data
