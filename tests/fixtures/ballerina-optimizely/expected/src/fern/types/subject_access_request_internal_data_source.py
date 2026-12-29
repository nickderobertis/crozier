

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestInternalDataSource(enum.StrEnum):
    """
    Subject Access Request Data Source
    """

    APP_BACKEND = "app_backend"
    APP_BACKEND_INFRA = "app_backend_infra"
    DATA_PLATFORM = "data_platform"
    DATAWAREHOUSE = "datawarehouse"
    EXTERNAL_SYSTEMS = "external_systems"
    OPTIMIZELY = "optimizely"
    OPTIMIZELY_ON_OPTIMIZELY = "optimizely_on_optimizely"
    PROGRAM_MANAGEMENT = "program_management"
    SECURITY = "security"
    BUSINESS_SYSTEMS = "business_systems"
    MARKETING = "marketing"
    TSE = "tse"

    def visit(
        self,
        app_backend: typing.Callable[[], T_Result],
        app_backend_infra: typing.Callable[[], T_Result],
        data_platform: typing.Callable[[], T_Result],
        datawarehouse: typing.Callable[[], T_Result],
        external_systems: typing.Callable[[], T_Result],
        optimizely: typing.Callable[[], T_Result],
        optimizely_on_optimizely: typing.Callable[[], T_Result],
        program_management: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
        business_systems: typing.Callable[[], T_Result],
        marketing: typing.Callable[[], T_Result],
        tse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubjectAccessRequestInternalDataSource.APP_BACKEND:
            return app_backend()
        if self is SubjectAccessRequestInternalDataSource.APP_BACKEND_INFRA:
            return app_backend_infra()
        if self is SubjectAccessRequestInternalDataSource.DATA_PLATFORM:
            return data_platform()
        if self is SubjectAccessRequestInternalDataSource.DATAWAREHOUSE:
            return datawarehouse()
        if self is SubjectAccessRequestInternalDataSource.EXTERNAL_SYSTEMS:
            return external_systems()
        if self is SubjectAccessRequestInternalDataSource.OPTIMIZELY:
            return optimizely()
        if self is SubjectAccessRequestInternalDataSource.OPTIMIZELY_ON_OPTIMIZELY:
            return optimizely_on_optimizely()
        if self is SubjectAccessRequestInternalDataSource.PROGRAM_MANAGEMENT:
            return program_management()
        if self is SubjectAccessRequestInternalDataSource.SECURITY:
            return security()
        if self is SubjectAccessRequestInternalDataSource.BUSINESS_SYSTEMS:
            return business_systems()
        if self is SubjectAccessRequestInternalDataSource.MARKETING:
            return marketing()
        if self is SubjectAccessRequestInternalDataSource.TSE:
            return tse()
