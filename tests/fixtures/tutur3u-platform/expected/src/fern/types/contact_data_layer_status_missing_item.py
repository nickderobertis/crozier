

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContactDataLayerStatusMissingItem(enum.StrEnum):
    SUPABASE_URL = "SUPABASE_URL"
    SUPABASE_SERVICE_ROLE_KEY = "SUPABASE_SERVICE_ROLE_KEY"

    def visit(
        self, supabase_url: typing.Callable[[], T_Result], supabase_service_role_key: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ContactDataLayerStatusMissingItem.SUPABASE_URL:
            return supabase_url()
        if self is ContactDataLayerStatusMissingItem.SUPABASE_SERVICE_ROLE_KEY:
            return supabase_service_role_key()
