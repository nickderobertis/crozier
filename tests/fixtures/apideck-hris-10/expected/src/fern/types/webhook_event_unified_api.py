

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEventUnifiedApi(enum.StrEnum):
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
        if self is WebhookEventUnifiedApi.ACCOUNTING:
            return accounting()
        if self is WebhookEventUnifiedApi.ATS:
            return ats()
        if self is WebhookEventUnifiedApi.CALENDAR:
            return calendar()
        if self is WebhookEventUnifiedApi.CRM:
            return crm()
        if self is WebhookEventUnifiedApi.CSP:
            return csp()
        if self is WebhookEventUnifiedApi.CUSTOMER_SUPPORT:
            return customer_support()
        if self is WebhookEventUnifiedApi.ECOMMERCE:
            return ecommerce()
        if self is WebhookEventUnifiedApi.EMAIL:
            return email()
        if self is WebhookEventUnifiedApi.EMAIL_MARKETING:
            return email_marketing()
        if self is WebhookEventUnifiedApi.EXPENSE_MANAGEMENT:
            return expense_management()
        if self is WebhookEventUnifiedApi.FILE_STORAGE:
            return file_storage()
        if self is WebhookEventUnifiedApi.FORM:
            return form()
        if self is WebhookEventUnifiedApi.HRIS:
            return hris()
        if self is WebhookEventUnifiedApi.LEAD:
            return lead()
        if self is WebhookEventUnifiedApi.PAYROLL:
            return payroll()
        if self is WebhookEventUnifiedApi.POS:
            return pos()
        if self is WebhookEventUnifiedApi.PROCUREMENT:
            return procurement()
        if self is WebhookEventUnifiedApi.PROJECT_MANAGEMENT:
            return project_management()
        if self is WebhookEventUnifiedApi.SCRIPT:
            return script()
        if self is WebhookEventUnifiedApi.SMS:
            return sms()
        if self is WebhookEventUnifiedApi.SPREADSHEET:
            return spreadsheet()
        if self is WebhookEventUnifiedApi.TEAM_MESSAGING:
            return team_messaging()
        if self is WebhookEventUnifiedApi.ISSUE_TRACKING:
            return issue_tracking()
        if self is WebhookEventUnifiedApi.TIME_REGISTRATION:
            return time_registration()
        if self is WebhookEventUnifiedApi.TRANSACTIONAL_EMAIL:
            return transactional_email()
        if self is WebhookEventUnifiedApi.VAULT:
            return vault()
        if self is WebhookEventUnifiedApi.DATA_WAREHOUSE:
            return data_warehouse()
