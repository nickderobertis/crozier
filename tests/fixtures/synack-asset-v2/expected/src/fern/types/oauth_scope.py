

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    ASSET_LR = "asset_lr"
    """
    Grants per-listing read access for all types of assets.
    """

    ASSET_SRT_LR = "asset_srt_lr"
    """
    Grants per-listing read access to assets that may be read by SRTs.
    """

    ASSET_OR = "asset_or"
    """
    Grants organization-level read access for all types of assets owned by a particular organization.
    """

    ASSET_BOSS_OW = "asset_boss_ow"
    """
    Grants organization-level access to assets owned by a particular organization that may be modified by BOSS users.
    """

    ASSET_BOSS_LW = "asset_boss_lw"
    """
    Grants per-listing write access to assets that may be modified by BOSS users.
    """

    ASSET_CLIENT_OW = "asset_client_ow"
    """
    Grants organization-level access to assets owned by a particular organization that may be modified by Client users.
    """

    ASSET_CLIENT_LW = "asset_client_lw"
    """
    Grants per-listing write access to assets that may be modified by Client users.
    """

    ASSET_USER_OR = "asset_user_or"
    """
    Grants user-level read access to asset stats that owned by a particular organization.
    """

    ASSET_GR = "asset_gr"
    """
    Grants unrestricted read access to all assets. Except for credential data of cloud accout assets.
    """

    ASSET_GW = "asset_gw"
    """
    Grants unrestricted write access to all assets.
    """

    ASSET_SCAN_GR = "asset_scan_gr"
    """
    Grants unrestricted read access to all assets. Including credential data of cloud account assets.
    """

    def visit(
        self,
        asset_lr: typing.Callable[[], T_Result],
        asset_srt_lr: typing.Callable[[], T_Result],
        asset_or: typing.Callable[[], T_Result],
        asset_boss_ow: typing.Callable[[], T_Result],
        asset_boss_lw: typing.Callable[[], T_Result],
        asset_client_ow: typing.Callable[[], T_Result],
        asset_client_lw: typing.Callable[[], T_Result],
        asset_user_or: typing.Callable[[], T_Result],
        asset_gr: typing.Callable[[], T_Result],
        asset_gw: typing.Callable[[], T_Result],
        asset_scan_gr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.ASSET_LR:
            return asset_lr()
        if self is OauthScope.ASSET_SRT_LR:
            return asset_srt_lr()
        if self is OauthScope.ASSET_OR:
            return asset_or()
        if self is OauthScope.ASSET_BOSS_OW:
            return asset_boss_ow()
        if self is OauthScope.ASSET_BOSS_LW:
            return asset_boss_lw()
        if self is OauthScope.ASSET_CLIENT_OW:
            return asset_client_ow()
        if self is OauthScope.ASSET_CLIENT_LW:
            return asset_client_lw()
        if self is OauthScope.ASSET_USER_OR:
            return asset_user_or()
        if self is OauthScope.ASSET_GR:
            return asset_gr()
        if self is OauthScope.ASSET_GW:
            return asset_gw()
        if self is OauthScope.ASSET_SCAN_GR:
            return asset_scan_gr()
