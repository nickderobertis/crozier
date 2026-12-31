

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterVersions(enum.StrEnum):
    """
    If not defined the latest version of Couchbase Server is deployed.
    * `latest` - the a static version representing a deployment of the most recent dataplane components
    """

    LATEST = "latest"
    ENTERPRISE650 = "enterprise-6.5.0"
    ENTERPRISE651 = "enterprise-6.5.1"
    ENTERPRISE660 = "enterprise-6.6.0"

    def visit(
        self,
        latest: typing.Callable[[], T_Result],
        enterprise650: typing.Callable[[], T_Result],
        enterprise651: typing.Callable[[], T_Result],
        enterprise660: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterVersions.LATEST:
            return latest()
        if self is ClusterVersions.ENTERPRISE650:
            return enterprise650()
        if self is ClusterVersions.ENTERPRISE651:
            return enterprise651()
        if self is ClusterVersions.ENTERPRISE660:
            return enterprise660()
