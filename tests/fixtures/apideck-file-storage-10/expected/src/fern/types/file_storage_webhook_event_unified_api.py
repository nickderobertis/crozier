

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileStorageWebhookEventUnifiedApi(enum.StrEnum):
    """
    Name of Apideck Unified API
    """

    ACCOUNTING = "accounting"
    ATS = "ats"
    CALENDAR = "calendar"
    CRM = "crm"
    CSP = "csp"
    CUSTOMER_SUPPORT = "customer-support"
    ECOMMERCE = "ecommerce"
    EMAIL = "email"
    EMAIL_MARKETING = "email-marketing"
    EXPENSE_MANAGEMENT = "expense-management"
    FILE_STORAGE = "file-storage"
    FORM = "form"
    HRIS = "hris"
    LEAD = "lead"
    PAYROLL = "payroll"
    POS = "pos"
    PROCUREMENT = "procurement"
    PROJECT_MANAGEMENT = "project-management"
    SCRIPT = "script"
    SMS = "sms"
    SPREADSHEET = "spreadsheet"
    TEAM_MESSAGING = "team-messaging"
    ISSUE_TRACKING = "issue-tracking"
    TIME_REGISTRATION = "time-registration"
    TRANSACTIONAL_EMAIL = "transactional-email"
    VAULT = "vault"
    DATA_WAREHOUSE = "data-warehouse"

    def visit(
        self,
        accounting: typing.Callable[[], T_Result],
        ats: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        crm: typing.Callable[[], T_Result],
        csp: typing.Callable[[], T_Result],
        customer_support: typing.Callable[[], T_Result],
        ecommerce: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        email_marketing: typing.Callable[[], T_Result],
        expense_management: typing.Callable[[], T_Result],
        file_storage: typing.Callable[[], T_Result],
        form: typing.Callable[[], T_Result],
        hris: typing.Callable[[], T_Result],
        lead: typing.Callable[[], T_Result],
        payroll: typing.Callable[[], T_Result],
        pos: typing.Callable[[], T_Result],
        procurement: typing.Callable[[], T_Result],
        project_management: typing.Callable[[], T_Result],
        script: typing.Callable[[], T_Result],
        sms: typing.Callable[[], T_Result],
        spreadsheet: typing.Callable[[], T_Result],
        team_messaging: typing.Callable[[], T_Result],
        issue_tracking: typing.Callable[[], T_Result],
        time_registration: typing.Callable[[], T_Result],
        transactional_email: typing.Callable[[], T_Result],
        vault: typing.Callable[[], T_Result],
        data_warehouse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FileStorageWebhookEventUnifiedApi.ACCOUNTING:
            return accounting()
        if self is FileStorageWebhookEventUnifiedApi.ATS:
            return ats()
        if self is FileStorageWebhookEventUnifiedApi.CALENDAR:
            return calendar()
        if self is FileStorageWebhookEventUnifiedApi.CRM:
            return crm()
        if self is FileStorageWebhookEventUnifiedApi.CSP:
            return csp()
        if self is FileStorageWebhookEventUnifiedApi.CUSTOMER_SUPPORT:
            return customer_support()
        if self is FileStorageWebhookEventUnifiedApi.ECOMMERCE:
            return ecommerce()
        if self is FileStorageWebhookEventUnifiedApi.EMAIL:
            return email()
        if self is FileStorageWebhookEventUnifiedApi.EMAIL_MARKETING:
            return email_marketing()
        if self is FileStorageWebhookEventUnifiedApi.EXPENSE_MANAGEMENT:
            return expense_management()
        if self is FileStorageWebhookEventUnifiedApi.FILE_STORAGE:
            return file_storage()
        if self is FileStorageWebhookEventUnifiedApi.FORM:
            return form()
        if self is FileStorageWebhookEventUnifiedApi.HRIS:
            return hris()
        if self is FileStorageWebhookEventUnifiedApi.LEAD:
            return lead()
        if self is FileStorageWebhookEventUnifiedApi.PAYROLL:
            return payroll()
        if self is FileStorageWebhookEventUnifiedApi.POS:
            return pos()
        if self is FileStorageWebhookEventUnifiedApi.PROCUREMENT:
            return procurement()
        if self is FileStorageWebhookEventUnifiedApi.PROJECT_MANAGEMENT:
            return project_management()
        if self is FileStorageWebhookEventUnifiedApi.SCRIPT:
            return script()
        if self is FileStorageWebhookEventUnifiedApi.SMS:
            return sms()
        if self is FileStorageWebhookEventUnifiedApi.SPREADSHEET:
            return spreadsheet()
        if self is FileStorageWebhookEventUnifiedApi.TEAM_MESSAGING:
            return team_messaging()
        if self is FileStorageWebhookEventUnifiedApi.ISSUE_TRACKING:
            return issue_tracking()
        if self is FileStorageWebhookEventUnifiedApi.TIME_REGISTRATION:
            return time_registration()
        if self is FileStorageWebhookEventUnifiedApi.TRANSACTIONAL_EMAIL:
            return transactional_email()
        if self is FileStorageWebhookEventUnifiedApi.VAULT:
            return vault()
        if self is FileStorageWebhookEventUnifiedApi.DATA_WAREHOUSE:
            return data_warehouse()
