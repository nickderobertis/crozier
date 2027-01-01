

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.allow_list_rules import AllowListRules
from ..types.bucket_role import BucketRole
from ..types.bucket_role_types import BucketRoleTypes
from ..types.cluster import Cluster
from ..types.cluster_health_response import ClusterHealthResponse
from ..types.cluster_status_response import ClusterStatusResponse
from ..types.cluster_versions import ClusterVersions
from ..types.conflict_resolution import ConflictResolution
from ..types.couchbase_bucket_spec import CouchbaseBucketSpec
from ..types.create_cluster_request_support_package import CreateClusterRequestSupportPackage
from ..types.db_user_username import DbUserUsername
from ..types.get_certificate_response import GetCertificateResponse
from ..types.list_allow_list_response import ListAllowListResponse
from ..types.list_buckets_response import ListBucketsResponse
from ..types.list_clusters_response import ListClustersResponse
from ..types.list_database_users_response import ListDatabaseUsersResponse
from ..types.server import Server
from ..types.update_allow_list_request import UpdateAllowListRequest
from ..types.update_bucket_spec import UpdateBucketSpec
from .raw_client import AsyncRawClustersClient, RawClustersClient


OMIT = typing.cast(typing.Any, ...)


class ClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClustersClient
        """
        return self._raw_client

    def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        cloud_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClustersResponse:
        """
        Return a paginated list of organization Clusters.

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        cloud_id : typing.Optional[str]
            Cloud ID for filtering cloud clusters.

        project_id : typing.Optional[str]
            Project ID for filtering project clusters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClustersResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.list(
            sort_by="name.desc",
            cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.list(
            page=page,
            per_page=per_page,
            sort_by=sort_by,
            cloud_id=cloud_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def create(
        self,
        *,
        name: str,
        cloud_id: str,
        project_id: str,
        servers: typing.Optional[typing.Sequence[Server]] = OMIT,
        support_package: typing.Optional[CreateClusterRequestSupportPackage] = OMIT,
        version: typing.Optional[ClusterVersions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates cluster in cloud, returns id of the cluster on success

        Parameters
        ----------
        name : str

        cloud_id : str

        project_id : str

        servers : typing.Optional[typing.Sequence[Server]]

        support_package : typing.Optional[CreateClusterRequestSupportPackage]

        version : typing.Optional[ClusterVersions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AwsInstances,
            AzureInstances,
            AzureVolumeTypes,
            CouchbaseServices,
            CreateClusterRequestSupportPackage,
            FernApi,
            Server,
            ServerAws,
            ServerAzure,
            SupportPackageType,
            SupportTimezones,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.create(
            name="name",
            cloud_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            project_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            servers=[
                Server(
                    size=3,
                    services=[CouchbaseServices.DATA, CouchbaseServices.DATA],
                    aws=ServerAws(
                        instance_size=AwsInstances.M5LARGE,
                        ebs_size_gib=9895,
                    ),
                    azure=ServerAzure(
                        instance_size=AzureInstances.STANDARD_F4S_V2,
                        volume_type=AzureVolumeTypes.P4,
                    ),
                ),
                Server(
                    size=3,
                    services=[CouchbaseServices.DATA, CouchbaseServices.DATA],
                    aws=ServerAws(
                        instance_size=AwsInstances.M5LARGE,
                        ebs_size_gib=9895,
                    ),
                    azure=ServerAzure(
                        instance_size=AzureInstances.STANDARD_F4S_V2,
                        volume_type=AzureVolumeTypes.P4,
                    ),
                ),
            ],
            support_package=CreateClusterRequestSupportPackage(
                type=SupportPackageType.ENTERPRISE,
                timezone=SupportTimezones.ET,
            ),
        )
        """
        _response = self._raw_client.create(
            name=name,
            cloud_id=cloud_id,
            project_id=project_id,
            servers=servers,
            support_package=support_package,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cluster:
        """
        Retrieve a cluster by ID

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cluster
            if found, returns a cluster.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.show(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.show(id, request_options=request_options)
        return _response.data

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Start a delete cluster job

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
        client.clusters.delete(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def list_buckets(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ListBucketsResponse:
        """
        Returns a list of existing cluster buckets

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBucketsResponse
            Cluster's bucket list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.list_buckets(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.list_buckets(id, request_options=request_options)
        return _response.data

    def create_bucket(
        self,
        id: str,
        *,
        name: str,
        memory_quota: int,
        replicas: typing.Optional[int] = OMIT,
        conflict_resolution: typing.Optional[ConflictResolution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CouchbaseBucketSpec:
        """
        Creates bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        name : str

        memory_quota : int

        replicas : typing.Optional[int]

        conflict_resolution : typing.Optional[ConflictResolution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CouchbaseBucketSpec
            Successfully created bucket

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.create_bucket(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            name="name",
            memory_quota=100,
            replicas=6,
        )
        """
        _response = self._raw_client.create_bucket(
            id,
            name=name,
            memory_quota=memory_quota,
            replicas=replicas,
            conflict_resolution=conflict_resolution,
            request_options=request_options,
        )
        return _response.data

    def update_bucket(
        self, id: str, *, request: UpdateBucketSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> CouchbaseBucketSpec:
        """
        Updates bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        request : UpdateBucketSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CouchbaseBucketSpec
            Successfully updated bucket

        Examples
        --------
        from fern import CouchbaseBucketSpec, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.update_bucket(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            request=[
                CouchbaseBucketSpec(
                    name="name",
                    memory_quota=100,
                    replicas=6,
                )
            ],
        )
        """
        _response = self._raw_client.update_bucket(id, request=request, request_options=request_options)
        return _response.data

    def delete_bucket(self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        name : str
            The name of the bucket to be deleted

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
        client.clusters.delete_bucket(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            name="name",
        )
        """
        _response = self._raw_client.delete_bucket(id, name=name, request_options=request_options)
        return _response.data

    def update_single_bucket(
        self, id: str, bucket_id: str, *, memory_quota: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the configuration of an existing bucket in a cluster

        Parameters
        ----------
        id : str
            Cluster ID

        bucket_id : str
            Bucket ID

        memory_quota : int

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
        client.clusters.update_single_bucket(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
            memory_quota=100,
        )
        """
        _response = self._raw_client.update_single_bucket(
            id, bucket_id, memory_quota=memory_quota, request_options=request_options
        )
        return _response.data

    def delete_single_bucket(
        self, id: str, bucket_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single bucket from the cluster

        Parameters
        ----------
        id : str
            Cluster ID

        bucket_id : str
            Bucket ID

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
        client.clusters.delete_single_bucket(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
        )
        """
        _response = self._raw_client.delete_single_bucket(id, bucket_id, request_options=request_options)
        return _response.data

    def health(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ClusterHealthResponse:
        """
        Retrieve Cluster health and status. Health stats of the cluster are returned only for clusters with `ready` status.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterHealthResponse
            Current Cluster Health and Status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.health(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.health(id, request_options=request_options)
        return _response.data

    def get_allowlist(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAllowListResponse:
        """
        Returns a list with all the allowed IP ranges/addresses

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAllowListResponse
            Returns allowlist

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_allowlist(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.get_allowlist(id, request_options=request_options)
        return _response.data

    def create_allowlist_entry(
        self,
        id: str,
        *,
        cidr_block: str,
        rule_type: AllowListRules,
        comment: typing.Optional[str] = OMIT,
        duration: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Appends entry sent to the allowlist

        Parameters
        ----------
        id : str
            Cluster ID

        cidr_block : str

        rule_type : AllowListRules

        comment : typing.Optional[str]

        duration : typing.Optional[str]
            The duration you would like the temporary cidr block to be active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AllowListRules, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.create_allowlist_entry(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            cidr_block="0.0.0.0/32",
            rule_type=AllowListRules.TEMPORARY,
            comment="comment",
            duration="1h0m0s",
        )
        """
        _response = self._raw_client.create_allowlist_entry(
            id,
            cidr_block=cidr_block,
            rule_type=rule_type,
            comment=comment,
            duration=duration,
            request_options=request_options,
        )
        return _response.data

    def update_allowlist(
        self, id: str, *, request: UpdateAllowListRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates allow list to received payload

        Parameters
        ----------
        id : str
            Cluster ID

        request : UpdateAllowListRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import AllowListEntry, AllowListRules, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.update_allowlist(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            request=[
                AllowListEntry(
                    cidr_block="0.0.0.0/32",
                    rule_type=AllowListRules.TEMPORARY,
                    duration="duration",
                    created_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    expires_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    updated_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    comment="comment",
                )
            ],
        )
        """
        _response = self._raw_client.update_allowlist(id, request=request, request_options=request_options)
        return _response.data

    def delete_allowlist_entry(
        self, id: str, *, cidr_block: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes entry from allowlist, will use CIDR block as key

        Parameters
        ----------
        id : str
            Cluster ID

        cidr_block : str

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
        client.clusters.delete_allowlist_entry(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            cidr_block="0.0.0.0/32",
        )
        """
        _response = self._raw_client.delete_allowlist_entry(id, cidr_block=cidr_block, request_options=request_options)
        return _response.data

    def get_certificate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCertificateResponse:
        """
        Retrieve a self-signed certificate to securely connect to the cluster. Required for both public and private connections.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCertificateResponse
            Returns a self-signed certificate

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.get_certificate(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.get_certificate(id, request_options=request_options)
        return _response.data

    def status(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ClusterStatusResponse:
        """
        Returns Cluster Status

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterStatusResponse
            Cluster Status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.status(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.status(id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        id: str,
        username_path_param: DbUserUsername,
        *,
        user_id: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        buckets: typing.Optional[typing.Sequence[BucketRole]] = OMIT,
        all_buckets_access: typing.Optional[BucketRoleTypes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a Cluster's Database User

        Parameters
        ----------
        id : str
            Cluster ID

        username_path_param : DbUserUsername
            Database User username

        user_id : typing.Optional[str]
            Organization user to update which is assigned to the database user.

        username : typing.Optional[str]

        password : typing.Optional[str]

        buckets : typing.Optional[typing.Sequence[BucketRole]]

        all_buckets_access : typing.Optional[BucketRoleTypes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import BucketRole, BucketRoleTypes, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.update_user(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            username_path_param="username",
            user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            username="username",
            password="password",
            buckets=[
                BucketRole(
                    bucket_name="bucketName",
                    bucket_access=[
                        BucketRoleTypes.DATA_WRITER,
                        BucketRoleTypes.DATA_WRITER,
                    ],
                ),
                BucketRole(
                    bucket_name="bucketName",
                    bucket_access=[
                        BucketRoleTypes.DATA_WRITER,
                        BucketRoleTypes.DATA_WRITER,
                    ],
                ),
            ],
            all_buckets_access=BucketRoleTypes.DATA_WRITER,
        )
        """
        _response = self._raw_client.update_user(
            id,
            username_path_param,
            user_id=user_id,
            username=username,
            password=password,
            buckets=buckets,
            all_buckets_access=all_buckets_access,
            request_options=request_options,
        )
        return _response.data

    def delete_user(
        self, id: str, username: DbUserUsername, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Cluster's Database User and revoke its access to the bucket(s)

        Parameters
        ----------
        id : str
            Cluster ID

        username : DbUserUsername
            Database User username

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
        client.clusters.delete_user(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            username="username",
        )
        """
        _response = self._raw_client.delete_user(id, username, request_options=request_options)
        return _response.data

    def list_users(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListDatabaseUsersResponse:
        """
        Returns a list of Cluster's Database Users.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDatabaseUsersResponse
            On success returns a list of Database users.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.list_users(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
        )
        """
        _response = self._raw_client.list_users(id, request_options=request_options)
        return _response.data

    def create_user(
        self,
        id: str,
        *,
        username: str,
        password: str,
        user_id: typing.Optional[str] = OMIT,
        buckets: typing.Optional[typing.Sequence[BucketRole]] = OMIT,
        all_buckets_access: typing.Optional[BucketRoleTypes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates Database user. A database user entity is required for applications to remotely authenticate on a cluster and access bucket data

        Parameters
        ----------
        id : str
            Cluster ID

        username : str

        password : str

        user_id : typing.Optional[str]
            Organization user which is assigned to the database user.

        buckets : typing.Optional[typing.Sequence[BucketRole]]

        all_buckets_access : typing.Optional[BucketRoleTypes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import BucketRole, BucketRoleTypes, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clusters.create_user(
            id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            username="username",
            password="password",
            buckets=[
                BucketRole(
                    bucket_name="bucketName",
                    bucket_access=[
                        BucketRoleTypes.DATA_WRITER,
                        BucketRoleTypes.DATA_WRITER,
                    ],
                ),
                BucketRole(
                    bucket_name="bucketName",
                    bucket_access=[
                        BucketRoleTypes.DATA_WRITER,
                        BucketRoleTypes.DATA_WRITER,
                    ],
                ),
            ],
            all_buckets_access=BucketRoleTypes.DATA_WRITER,
        )
        """
        _response = self._raw_client.create_user(
            id,
            username=username,
            password=password,
            user_id=user_id,
            buckets=buckets,
            all_buckets_access=all_buckets_access,
            request_options=request_options,
        )
        return _response.data


class AsyncClustersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClustersClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        sort_by: typing.Optional[str] = None,
        cloud_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClustersResponse:
        """
        Return a paginated list of organization Clusters.

        Parameters
        ----------
        page : typing.Optional[int]
            Sets how many results you would like to have on each page

        per_page : typing.Optional[int]
            Sets what page you would like to view

        sort_by : typing.Optional[str]
            Sets order of how you would like to sort results and also the key you would like to order by

        cloud_id : typing.Optional[str]
            Cloud ID for filtering cloud clusters.

        project_id : typing.Optional[str]
            Project ID for filtering project clusters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClustersResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.list(
                sort_by="name.desc",
                cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            page=page,
            per_page=per_page,
            sort_by=sort_by,
            cloud_id=cloud_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def create(
        self,
        *,
        name: str,
        cloud_id: str,
        project_id: str,
        servers: typing.Optional[typing.Sequence[Server]] = OMIT,
        support_package: typing.Optional[CreateClusterRequestSupportPackage] = OMIT,
        version: typing.Optional[ClusterVersions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates cluster in cloud, returns id of the cluster on success

        Parameters
        ----------
        name : str

        cloud_id : str

        project_id : str

        servers : typing.Optional[typing.Sequence[Server]]

        support_package : typing.Optional[CreateClusterRequestSupportPackage]

        version : typing.Optional[ClusterVersions]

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
            AwsInstances,
            AzureInstances,
            AzureVolumeTypes,
            CouchbaseServices,
            CreateClusterRequestSupportPackage,
            Server,
            ServerAws,
            ServerAzure,
            SupportPackageType,
            SupportTimezones,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.create(
                name="name",
                cloud_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                project_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                servers=[
                    Server(
                        size=3,
                        services=[CouchbaseServices.DATA, CouchbaseServices.DATA],
                        aws=ServerAws(
                            instance_size=AwsInstances.M5LARGE,
                            ebs_size_gib=9895,
                        ),
                        azure=ServerAzure(
                            instance_size=AzureInstances.STANDARD_F4S_V2,
                            volume_type=AzureVolumeTypes.P4,
                        ),
                    ),
                    Server(
                        size=3,
                        services=[CouchbaseServices.DATA, CouchbaseServices.DATA],
                        aws=ServerAws(
                            instance_size=AwsInstances.M5LARGE,
                            ebs_size_gib=9895,
                        ),
                        azure=ServerAzure(
                            instance_size=AzureInstances.STANDARD_F4S_V2,
                            volume_type=AzureVolumeTypes.P4,
                        ),
                    ),
                ],
                support_package=CreateClusterRequestSupportPackage(
                    type=SupportPackageType.ENTERPRISE,
                    timezone=SupportTimezones.ET,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            name=name,
            cloud_id=cloud_id,
            project_id=project_id,
            servers=servers,
            support_package=support_package,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def show(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cluster:
        """
        Retrieve a cluster by ID

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cluster
            if found, returns a cluster.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.show(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.show(id, request_options=request_options)
        return _response.data

    async def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Start a delete cluster job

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
            await client.clusters.delete(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def list_buckets(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListBucketsResponse:
        """
        Returns a list of existing cluster buckets

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListBucketsResponse
            Cluster's bucket list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.list_buckets(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_buckets(id, request_options=request_options)
        return _response.data

    async def create_bucket(
        self,
        id: str,
        *,
        name: str,
        memory_quota: int,
        replicas: typing.Optional[int] = OMIT,
        conflict_resolution: typing.Optional[ConflictResolution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CouchbaseBucketSpec:
        """
        Creates bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        name : str

        memory_quota : int

        replicas : typing.Optional[int]

        conflict_resolution : typing.Optional[ConflictResolution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CouchbaseBucketSpec
            Successfully created bucket

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.create_bucket(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                name="name",
                memory_quota=100,
                replicas=6,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bucket(
            id,
            name=name,
            memory_quota=memory_quota,
            replicas=replicas,
            conflict_resolution=conflict_resolution,
            request_options=request_options,
        )
        return _response.data

    async def update_bucket(
        self, id: str, *, request: UpdateBucketSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> CouchbaseBucketSpec:
        """
        Updates bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        request : UpdateBucketSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CouchbaseBucketSpec
            Successfully updated bucket

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CouchbaseBucketSpec

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.update_bucket(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                request=[
                    CouchbaseBucketSpec(
                        name="name",
                        memory_quota=100,
                        replicas=6,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_bucket(id, request=request, request_options=request_options)
        return _response.data

    async def delete_bucket(
        self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes bucket in cluster specified with cluster id parameter

        Parameters
        ----------
        id : str
            Cluster ID

        name : str
            The name of the bucket to be deleted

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
            await client.clusters.delete_bucket(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bucket(id, name=name, request_options=request_options)
        return _response.data

    async def update_single_bucket(
        self, id: str, bucket_id: str, *, memory_quota: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates the configuration of an existing bucket in a cluster

        Parameters
        ----------
        id : str
            Cluster ID

        bucket_id : str
            Bucket ID

        memory_quota : int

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
            await client.clusters.update_single_bucket(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
                memory_quota=100,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_single_bucket(
            id, bucket_id, memory_quota=memory_quota, request_options=request_options
        )
        return _response.data

    async def delete_single_bucket(
        self, id: str, bucket_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single bucket from the cluster

        Parameters
        ----------
        id : str
            Cluster ID

        bucket_id : str
            Bucket ID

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
            await client.clusters.delete_single_bucket(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_single_bucket(id, bucket_id, request_options=request_options)
        return _response.data

    async def health(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterHealthResponse:
        """
        Retrieve Cluster health and status. Health stats of the cluster are returned only for clusters with `ready` status.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterHealthResponse
            Current Cluster Health and Status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.health(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.health(id, request_options=request_options)
        return _response.data

    async def get_allowlist(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAllowListResponse:
        """
        Returns a list with all the allowed IP ranges/addresses

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAllowListResponse
            Returns allowlist

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_allowlist(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_allowlist(id, request_options=request_options)
        return _response.data

    async def create_allowlist_entry(
        self,
        id: str,
        *,
        cidr_block: str,
        rule_type: AllowListRules,
        comment: typing.Optional[str] = OMIT,
        duration: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Appends entry sent to the allowlist

        Parameters
        ----------
        id : str
            Cluster ID

        cidr_block : str

        rule_type : AllowListRules

        comment : typing.Optional[str]

        duration : typing.Optional[str]
            The duration you would like the temporary cidr block to be active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AllowListRules, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.create_allowlist_entry(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                cidr_block="0.0.0.0/32",
                rule_type=AllowListRules.TEMPORARY,
                comment="comment",
                duration="1h0m0s",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_allowlist_entry(
            id,
            cidr_block=cidr_block,
            rule_type=rule_type,
            comment=comment,
            duration=duration,
            request_options=request_options,
        )
        return _response.data

    async def update_allowlist(
        self, id: str, *, request: UpdateAllowListRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Updates allow list to received payload

        Parameters
        ----------
        id : str
            Cluster ID

        request : UpdateAllowListRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AllowListEntry, AllowListRules, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.update_allowlist(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                request=[
                    AllowListEntry(
                        cidr_block="0.0.0.0/32",
                        rule_type=AllowListRules.TEMPORARY,
                        duration="duration",
                        created_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        expires_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        updated_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        comment="comment",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_allowlist(id, request=request, request_options=request_options)
        return _response.data

    async def delete_allowlist_entry(
        self, id: str, *, cidr_block: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes entry from allowlist, will use CIDR block as key

        Parameters
        ----------
        id : str
            Cluster ID

        cidr_block : str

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
            await client.clusters.delete_allowlist_entry(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                cidr_block="0.0.0.0/32",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_allowlist_entry(
            id, cidr_block=cidr_block, request_options=request_options
        )
        return _response.data

    async def get_certificate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCertificateResponse:
        """
        Retrieve a self-signed certificate to securely connect to the cluster. Required for both public and private connections.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCertificateResponse
            Returns a self-signed certificate

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.get_certificate(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_certificate(id, request_options=request_options)
        return _response.data

    async def status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterStatusResponse:
        """
        Returns Cluster Status

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterStatusResponse
            Cluster Status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.status(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.status(id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        id: str,
        username_path_param: DbUserUsername,
        *,
        user_id: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        buckets: typing.Optional[typing.Sequence[BucketRole]] = OMIT,
        all_buckets_access: typing.Optional[BucketRoleTypes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a Cluster's Database User

        Parameters
        ----------
        id : str
            Cluster ID

        username_path_param : DbUserUsername
            Database User username

        user_id : typing.Optional[str]
            Organization user to update which is assigned to the database user.

        username : typing.Optional[str]

        password : typing.Optional[str]

        buckets : typing.Optional[typing.Sequence[BucketRole]]

        all_buckets_access : typing.Optional[BucketRoleTypes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BucketRole, BucketRoleTypes

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.update_user(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                username_path_param="username",
                user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                username="username",
                password="password",
                buckets=[
                    BucketRole(
                        bucket_name="bucketName",
                        bucket_access=[
                            BucketRoleTypes.DATA_WRITER,
                            BucketRoleTypes.DATA_WRITER,
                        ],
                    ),
                    BucketRole(
                        bucket_name="bucketName",
                        bucket_access=[
                            BucketRoleTypes.DATA_WRITER,
                            BucketRoleTypes.DATA_WRITER,
                        ],
                    ),
                ],
                all_buckets_access=BucketRoleTypes.DATA_WRITER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            id,
            username_path_param,
            user_id=user_id,
            username=username,
            password=password,
            buckets=buckets,
            all_buckets_access=all_buckets_access,
            request_options=request_options,
        )
        return _response.data

    async def delete_user(
        self, id: str, username: DbUserUsername, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Cluster's Database User and revoke its access to the bucket(s)

        Parameters
        ----------
        id : str
            Cluster ID

        username : DbUserUsername
            Database User username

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
            await client.clusters.delete_user(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(id, username, request_options=request_options)
        return _response.data

    async def list_users(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListDatabaseUsersResponse:
        """
        Returns a list of Cluster's Database Users.

        Parameters
        ----------
        id : str
            Cluster ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDatabaseUsersResponse
            On success returns a list of Database users.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.list_users(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users(id, request_options=request_options)
        return _response.data

    async def create_user(
        self,
        id: str,
        *,
        username: str,
        password: str,
        user_id: typing.Optional[str] = OMIT,
        buckets: typing.Optional[typing.Sequence[BucketRole]] = OMIT,
        all_buckets_access: typing.Optional[BucketRoleTypes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates Database user. A database user entity is required for applications to remotely authenticate on a cluster and access bucket data

        Parameters
        ----------
        id : str
            Cluster ID

        username : str

        password : str

        user_id : typing.Optional[str]
            Organization user which is assigned to the database user.

        buckets : typing.Optional[typing.Sequence[BucketRole]]

        all_buckets_access : typing.Optional[BucketRoleTypes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BucketRole, BucketRoleTypes

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clusters.create_user(
                id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
                user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                username="username",
                password="password",
                buckets=[
                    BucketRole(
                        bucket_name="bucketName",
                        bucket_access=[
                            BucketRoleTypes.DATA_WRITER,
                            BucketRoleTypes.DATA_WRITER,
                        ],
                    ),
                    BucketRole(
                        bucket_name="bucketName",
                        bucket_access=[
                            BucketRoleTypes.DATA_WRITER,
                            BucketRoleTypes.DATA_WRITER,
                        ],
                    ),
                ],
                all_buckets_access=BucketRoleTypes.DATA_WRITER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            id,
            username=username,
            password=password,
            user_id=user_id,
            buckets=buckets,
            all_buckets_access=all_buckets_access,
            request_options=request_options,
        )
        return _response.data
