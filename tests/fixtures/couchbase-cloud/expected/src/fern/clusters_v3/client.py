

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.v3bucket_roles import V3BucketRoles
from ..types.v3cluster import V3Cluster
from ..types.v3cluster_list import V3ClusterList
from ..types.v3cluster_status_response import V3ClusterStatusResponse
from ..types.v3create_cluster_user_request_buckets import V3CreateClusterUserRequestBuckets
from ..types.v3environment import V3Environment
from ..types.v3place import V3Place
from ..types.v3servers import V3Servers
from ..types.v3support_package import V3SupportPackage
from ..types.v3update_cluster_support_request_support_package import V3UpdateClusterSupportRequestSupportPackage
from .raw_client import AsyncRawClustersV3Client, RawClustersV3Client


OMIT = typing.cast(typing.Any, ...)


class ClustersV3Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClustersV3Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClustersV3Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClustersV3Client
        """
        return self._raw_client

    def clusters_v3list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        cloud_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V3ClusterList:
        """
        Returns a paginated list of all clusters

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        cloud_id : typing.Optional[str]
            Cloud ID for filtering cloud clusters.

        project_id : typing.Optional[str]
            Project ID for filtering project clusters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3ClusterList
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3list(
            cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.clusters_v3list(
            page=page, per_page=per_page, cloud_id=cloud_id, project_id=project_id, request_options=request_options
        )
        return _response.data

    def clusters_v3create(
        self,
        *,
        environment: V3Environment,
        cluster_name: str,
        project_id: str,
        place: V3Place,
        servers: typing.Sequence[V3Servers],
        support_package: V3SupportPackage,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a cluster with the given specifications and returns the id of the cluster on success

        Parameters
        ----------
        environment : V3Environment

        cluster_name : str
            Name of the cluster

        project_id : str
            Uniquely identifiable projectId

        place : V3Place

        servers : typing.Sequence[V3Servers]
            Server specifications for creating the cluster

        support_package : V3SupportPackage

        description : typing.Optional[str]
            A short description that describes the cluster

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            FernApi,
            V3CouchbaseServices,
            V3Environment,
            V3Place,
            V3PlaceHosted,
            V3Provider,
            V3Servers,
            V3ServersStorage,
            V3StorageType,
            V3SupportPackage,
            V3SupportPackageTimezones,
            V3SupportPackageType,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3create(
            environment=V3Environment.HOSTED,
            cluster_name="Demo G2 Cluster",
            project_id="99d9487a-235b-4b5f-b610-577a60edb911",
            description="Example description of a G2 cluster",
            place=V3Place(
                single_az=True,
                hosted=V3PlaceHosted(
                    provider=V3Provider.AWS,
                    region="us-west-2",
                    cidr="10.21.0.0/16",
                ),
            ),
            servers=[
                V3Servers(
                    size=4,
                    compute="m5.xlarge",
                    services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                    storage=V3ServersStorage(
                        type=V3StorageType.GP3,
                        iops=3000,
                        size=50,
                    ),
                ),
                V3Servers(
                    size=4,
                    compute="m5.xlarge",
                    services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                    storage=V3ServersStorage(
                        type=V3StorageType.GP3,
                        iops=3000,
                        size=50,
                    ),
                ),
            ],
            support_package=V3SupportPackage(
                timezone=V3SupportPackageTimezones.IST,
                type=V3SupportPackageType.DEVELOPER_PRO,
            ),
        )
        """
        _response = self._raw_client.clusters_v3create(
            environment=environment,
            cluster_name=cluster_name,
            project_id=project_id,
            place=place,
            servers=servers,
            support_package=support_package,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def clusters_v3show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> V3Cluster:
        """
        Retrieves cluster information using the provided cluster ID

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3Cluster
            If found, returns the cluster information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3show(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.clusters_v3show(id, request_options=request_options)
        return _response.data

    def clusters_v3delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Starts the deletion process for the cluster

        Parameters
        ----------
        id : str
            Cluster ID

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
        client.clusters_v3.clusters_v3delete(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.clusters_v3delete(id, request_options=request_options)
        return _response.data

    def clusters_v3status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> V3ClusterStatusResponse:
        """
        Gets cluster status

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3ClusterStatusResponse
            Cluster status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3status(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.clusters_v3status(id, request_options=request_options)
        return _response.data

    def clusters_v3update_meta(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the cluster metadata

        Parameters
        ----------
        id : str
            Cluster ID

        name : typing.Optional[str]

        description : typing.Optional[str]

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
        client.clusters_v3.clusters_v3update_meta(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            name="name",
            description="description",
        )
        """
        _response = self._raw_client.clusters_v3update_meta(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def clusters_v3update_servers(
        self, id: str, *, servers: typing.Sequence[V3Servers], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the cluster server group to scale in / out, up / down

        Parameters
        ----------
        id : str
            Cluster ID

        servers : typing.Sequence[V3Servers]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            FernApi,
            V3CouchbaseServices,
            V3Servers,
            V3ServersStorage,
            V3StorageType,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3update_servers(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            servers=[
                V3Servers(
                    size=4,
                    compute="m5.xlarge",
                    services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                    storage=V3ServersStorage(
                        type=V3StorageType.GP3,
                        iops=3000,
                        size=50,
                    ),
                ),
                V3Servers(
                    size=4,
                    compute="m5.xlarge",
                    services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                    storage=V3ServersStorage(
                        type=V3StorageType.GP3,
                        iops=3000,
                        size=50,
                    ),
                ),
            ],
        )
        """
        _response = self._raw_client.clusters_v3update_servers(id, servers=servers, request_options=request_options)
        return _response.data

    def clusters_v3update_support(
        self,
        id: str,
        *,
        support_package: V3UpdateClusterSupportRequestSupportPackage,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the cluster support package details

        Parameters
        ----------
        id : str
            Cluster ID

        support_package : V3UpdateClusterSupportRequestSupportPackage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            FernApi,
            V3SupportPackageTimezones,
            V3SupportPackageType,
            V3UpdateClusterSupportRequestSupportPackage,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3update_support(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            support_package=V3UpdateClusterSupportRequestSupportPackage(
                timezone=V3SupportPackageTimezones.IST,
                type=V3SupportPackageType.DEVELOPER_PRO,
            ),
        )
        """
        _response = self._raw_client.clusters_v3update_support(
            id, support_package=support_package, request_options=request_options
        )
        return _response.data

    def clusters_v3create_user(
        self,
        id: str,
        *,
        username: str,
        password: str,
        all_buckets_access: typing.Optional[V3BucketRoles] = OMIT,
        buckets: typing.Optional[typing.Sequence[V3CreateClusterUserRequestBuckets]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new user for a cluster with access to buckets/scopes

        Parameters
        ----------
        id : str
            Cluster ID

        username : str

        password : str

        all_buckets_access : typing.Optional[V3BucketRoles]

        buckets : typing.Optional[typing.Sequence[V3CreateClusterUserRequestBuckets]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, V3BucketRoles, V3CreateClusterUserRequestBuckets

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters_v3.clusters_v3create_user(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            username="user1",
            password="Password123!",
            buckets=[
                V3CreateClusterUserRequestBuckets(
                    name="bucket1",
                    scope="_default",
                    access=V3BucketRoles.DATA_WRITER,
                ),
                V3CreateClusterUserRequestBuckets(
                    name="bucket1",
                    scope="_default",
                    access=V3BucketRoles.DATA_WRITER,
                ),
            ],
        )
        """
        _response = self._raw_client.clusters_v3create_user(
            id,
            username=username,
            password=password,
            all_buckets_access=all_buckets_access,
            buckets=buckets,
            request_options=request_options,
        )
        return _response.data


class AsyncClustersV3Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClustersV3Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClustersV3Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClustersV3Client
        """
        return self._raw_client

    async def clusters_v3list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        cloud_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> V3ClusterList:
        """
        Returns a paginated list of all clusters

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        cloud_id : typing.Optional[str]
            Cloud ID for filtering cloud clusters.

        project_id : typing.Optional[str]
            Project ID for filtering project clusters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3ClusterList
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3list(
                cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3list(
            page=page, per_page=per_page, cloud_id=cloud_id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def clusters_v3create(
        self,
        *,
        environment: V3Environment,
        cluster_name: str,
        project_id: str,
        place: V3Place,
        servers: typing.Sequence[V3Servers],
        support_package: V3SupportPackage,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a cluster with the given specifications and returns the id of the cluster on success

        Parameters
        ----------
        environment : V3Environment

        cluster_name : str
            Name of the cluster

        project_id : str
            Uniquely identifiable projectId

        place : V3Place

        servers : typing.Sequence[V3Servers]
            Server specifications for creating the cluster

        support_package : V3SupportPackage

        description : typing.Optional[str]
            A short description that describes the cluster

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            V3CouchbaseServices,
            V3Environment,
            V3Place,
            V3PlaceHosted,
            V3Provider,
            V3Servers,
            V3ServersStorage,
            V3StorageType,
            V3SupportPackage,
            V3SupportPackageTimezones,
            V3SupportPackageType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3create(
                environment=V3Environment.HOSTED,
                cluster_name="Demo G2 Cluster",
                project_id="99d9487a-235b-4b5f-b610-577a60edb911",
                description="Example description of a G2 cluster",
                place=V3Place(
                    single_az=True,
                    hosted=V3PlaceHosted(
                        provider=V3Provider.AWS,
                        region="us-west-2",
                        cidr="10.21.0.0/16",
                    ),
                ),
                servers=[
                    V3Servers(
                        size=4,
                        compute="m5.xlarge",
                        services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                        storage=V3ServersStorage(
                            type=V3StorageType.GP3,
                            iops=3000,
                            size=50,
                        ),
                    ),
                    V3Servers(
                        size=4,
                        compute="m5.xlarge",
                        services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                        storage=V3ServersStorage(
                            type=V3StorageType.GP3,
                            iops=3000,
                            size=50,
                        ),
                    ),
                ],
                support_package=V3SupportPackage(
                    timezone=V3SupportPackageTimezones.IST,
                    type=V3SupportPackageType.DEVELOPER_PRO,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3create(
            environment=environment,
            cluster_name=cluster_name,
            project_id=project_id,
            place=place,
            servers=servers,
            support_package=support_package,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def clusters_v3show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> V3Cluster:
        """
        Retrieves cluster information using the provided cluster ID

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3Cluster
            If found, returns the cluster information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3show(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3show(id, request_options=request_options)
        return _response.data

    async def clusters_v3delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Starts the deletion process for the cluster

        Parameters
        ----------
        id : str
            Cluster ID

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
            await client.clusters_v3.clusters_v3delete(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3delete(id, request_options=request_options)
        return _response.data

    async def clusters_v3status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> V3ClusterStatusResponse:
        """
        Gets cluster status

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        V3ClusterStatusResponse
            Cluster status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3status(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3status(id, request_options=request_options)
        return _response.data

    async def clusters_v3update_meta(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the cluster metadata

        Parameters
        ----------
        id : str
            Cluster ID

        name : typing.Optional[str]

        description : typing.Optional[str]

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
            await client.clusters_v3.clusters_v3update_meta(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                name="name",
                description="description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3update_meta(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def clusters_v3update_servers(
        self, id: str, *, servers: typing.Sequence[V3Servers], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the cluster server group to scale in / out, up / down

        Parameters
        ----------
        id : str
            Cluster ID

        servers : typing.Sequence[V3Servers]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            V3CouchbaseServices,
            V3Servers,
            V3ServersStorage,
            V3StorageType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3update_servers(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                servers=[
                    V3Servers(
                        size=4,
                        compute="m5.xlarge",
                        services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                        storage=V3ServersStorage(
                            type=V3StorageType.GP3,
                            iops=3000,
                            size=50,
                        ),
                    ),
                    V3Servers(
                        size=4,
                        compute="m5.xlarge",
                        services=[V3CouchbaseServices.DATA, V3CouchbaseServices.INDEX],
                        storage=V3ServersStorage(
                            type=V3StorageType.GP3,
                            iops=3000,
                            size=50,
                        ),
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3update_servers(
            id, servers=servers, request_options=request_options
        )
        return _response.data

    async def clusters_v3update_support(
        self,
        id: str,
        *,
        support_package: V3UpdateClusterSupportRequestSupportPackage,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the cluster support package details

        Parameters
        ----------
        id : str
            Cluster ID

        support_package : V3UpdateClusterSupportRequestSupportPackage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            V3SupportPackageTimezones,
            V3SupportPackageType,
            V3UpdateClusterSupportRequestSupportPackage,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3update_support(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                support_package=V3UpdateClusterSupportRequestSupportPackage(
                    timezone=V3SupportPackageTimezones.IST,
                    type=V3SupportPackageType.DEVELOPER_PRO,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3update_support(
            id, support_package=support_package, request_options=request_options
        )
        return _response.data

    async def clusters_v3create_user(
        self,
        id: str,
        *,
        username: str,
        password: str,
        all_buckets_access: typing.Optional[V3BucketRoles] = OMIT,
        buckets: typing.Optional[typing.Sequence[V3CreateClusterUserRequestBuckets]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates a new user for a cluster with access to buckets/scopes

        Parameters
        ----------
        id : str
            Cluster ID

        username : str

        password : str

        all_buckets_access : typing.Optional[V3BucketRoles]

        buckets : typing.Optional[typing.Sequence[V3CreateClusterUserRequestBuckets]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, V3BucketRoles, V3CreateClusterUserRequestBuckets

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters_v3.clusters_v3create_user(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                username="user1",
                password="Password123!",
                buckets=[
                    V3CreateClusterUserRequestBuckets(
                        name="bucket1",
                        scope="_default",
                        access=V3BucketRoles.DATA_WRITER,
                    ),
                    V3CreateClusterUserRequestBuckets(
                        name="bucket1",
                        scope="_default",
                        access=V3BucketRoles.DATA_WRITER,
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clusters_v3create_user(
            id,
            username=username,
            password=password,
            all_buckets_access=all_buckets_access,
            buckets=buckets,
            request_options=request_options,
        )
        return _response.data
