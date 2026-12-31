

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CronConfigurationErrorError(enum.StrEnum):
    CRON_SECRET_OR_VERCEL_CRON_SECRET_IS_NOT_SET = "CRON_SECRET or VERCEL_CRON_SECRET is not set"
    DISCORD_APP_DEPLOYMENT_URL_IS_NOT_SET = "DISCORD_APP_DEPLOYMENT_URL is not set"

    def visit(
        self,
        cron_secret_or_vercel_cron_secret_is_not_set: typing.Callable[[], T_Result],
        discord_app_deployment_url_is_not_set: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CronConfigurationErrorError.CRON_SECRET_OR_VERCEL_CRON_SECRET_IS_NOT_SET:
            return cron_secret_or_vercel_cron_secret_is_not_set()
        if self is CronConfigurationErrorError.DISCORD_APP_DEPLOYMENT_URL_IS_NOT_SET:
            return discord_app_deployment_url_is_not_set()
