

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1ProjectStatusDatabaseType(enum.StrEnum):
    """
    Database type.
    """

    DB_UNKNOWN = "DB_UNKNOWN"
    DB_INFRA_SPANNER = "DB_INFRA_SPANNER"
    DB_CLOUD_SQL_POSTGRES = "DB_CLOUD_SQL_POSTGRES"

    def visit(
        self,
        db_unknown: typing.Callable[[], T_Result],
        db_infra_spanner: typing.Callable[[], T_Result],
        db_cloud_sql_postgres: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1ProjectStatusDatabaseType.DB_UNKNOWN:
            return db_unknown()
        if self is GoogleCloudContentwarehouseV1ProjectStatusDatabaseType.DB_INFRA_SPANNER:
            return db_infra_spanner()
        if self is GoogleCloudContentwarehouseV1ProjectStatusDatabaseType.DB_CLOUD_SQL_POSTGRES:
            return db_cloud_sql_postgres()
