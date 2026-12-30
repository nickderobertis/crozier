

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleInternalCommunicationsInstantmessagingV1IdType(enum.StrEnum):
    """
    type defines what the id field contains, e.g. phone number, Fi-number, Gaia ID etc.
    """

    UNSET = "UNSET"
    PHONE_NUMBER = "PHONE_NUMBER"
    GROUP_ID = "GROUP_ID"
    FIREBALL_BOT = "FIREBALL_BOT"
    CALL_CONTROLLER = "CALL_CONTROLLER"
    SUGGESTER = "SUGGESTER"
    FI_ID = "FI_ID"
    SYSTEM = "SYSTEM"
    DUO_BOT = "DUO_BOT"
    MATCHBOX_ID = "MATCHBOX_ID"
    RCS_BOT = "RCS_BOT"
    WIREBALL = "WIREBALL"
    SERVICE_ACCOUNT = "SERVICE_ACCOUNT"
    DEVICE_ID = "DEVICE_ID"
    FOREIGN_RCS_GROUP = "FOREIGN_RCS_GROUP"
    DITTO = "DITTO"
    EMAIL = "EMAIL"
    GAIA_ID = "GAIA_ID"
    LIGHTER_ID = "LIGHTER_ID"
    OPAQUE_ID = "OPAQUE_ID"
    SERVER = "SERVER"
    SHORT_CODE = "SHORT_CODE"
    CLOUDCAST_PLAYER_ID = "CLOUDCAST_PLAYER_ID"
    CHROMOTING_ID = "CHROMOTING_ID"
    UNNORMALIZABLE_PHONE_NUMBER = "UNNORMALIZABLE_PHONE_NUMBER"
    NOT_KNOWN = "NOT_KNOWN"
    ANDROID_ID = "ANDROID_ID"
    NEARBY_ID = "NEARBY_ID"
    WAZE_ID = "WAZE_ID"
    GUEST = "GUEST"
    MESSAGES_DATA_DONATION = "MESSAGES_DATA_DONATION"
    DUO_CLIP_ID = "DUO_CLIP_ID"
    ACCOUNT_ID = "ACCOUNT_ID"
    CARRIER_ID = "CARRIER_ID"
    EXTERNAL_PARTNER_ID = "EXTERNAL_PARTNER_ID"
    UNAUTHENTICATED_USER_ID = "UNAUTHENTICATED_USER_ID"
    SUPPORT_CASES_ID = "SUPPORT_CASES_ID"
    FITBIT_P11ID = "FITBIT_P11_ID"
    SHORT_PHONE_NUMBER = "SHORT_PHONE_NUMBER"
    USER_HANDLE = "USER_HANDLE"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        group_id: typing.Callable[[], T_Result],
        fireball_bot: typing.Callable[[], T_Result],
        call_controller: typing.Callable[[], T_Result],
        suggester: typing.Callable[[], T_Result],
        fi_id: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        duo_bot: typing.Callable[[], T_Result],
        matchbox_id: typing.Callable[[], T_Result],
        rcs_bot: typing.Callable[[], T_Result],
        wireball: typing.Callable[[], T_Result],
        service_account: typing.Callable[[], T_Result],
        device_id: typing.Callable[[], T_Result],
        foreign_rcs_group: typing.Callable[[], T_Result],
        ditto: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        gaia_id: typing.Callable[[], T_Result],
        lighter_id: typing.Callable[[], T_Result],
        opaque_id: typing.Callable[[], T_Result],
        server: typing.Callable[[], T_Result],
        short_code: typing.Callable[[], T_Result],
        cloudcast_player_id: typing.Callable[[], T_Result],
        chromoting_id: typing.Callable[[], T_Result],
        unnormalizable_phone_number: typing.Callable[[], T_Result],
        not_known: typing.Callable[[], T_Result],
        android_id: typing.Callable[[], T_Result],
        nearby_id: typing.Callable[[], T_Result],
        waze_id: typing.Callable[[], T_Result],
        guest: typing.Callable[[], T_Result],
        messages_data_donation: typing.Callable[[], T_Result],
        duo_clip_id: typing.Callable[[], T_Result],
        account_id: typing.Callable[[], T_Result],
        carrier_id: typing.Callable[[], T_Result],
        external_partner_id: typing.Callable[[], T_Result],
        unauthenticated_user_id: typing.Callable[[], T_Result],
        support_cases_id: typing.Callable[[], T_Result],
        fitbit_p11id: typing.Callable[[], T_Result],
        short_phone_number: typing.Callable[[], T_Result],
        user_handle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.UNSET:
            return unset()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.PHONE_NUMBER:
            return phone_number()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.GROUP_ID:
            return group_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.FIREBALL_BOT:
            return fireball_bot()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.CALL_CONTROLLER:
            return call_controller()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SUGGESTER:
            return suggester()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.FI_ID:
            return fi_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SYSTEM:
            return system()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.DUO_BOT:
            return duo_bot()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.MATCHBOX_ID:
            return matchbox_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.RCS_BOT:
            return rcs_bot()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.WIREBALL:
            return wireball()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SERVICE_ACCOUNT:
            return service_account()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.DEVICE_ID:
            return device_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.FOREIGN_RCS_GROUP:
            return foreign_rcs_group()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.DITTO:
            return ditto()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.EMAIL:
            return email()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.GAIA_ID:
            return gaia_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.LIGHTER_ID:
            return lighter_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.OPAQUE_ID:
            return opaque_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SERVER:
            return server()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SHORT_CODE:
            return short_code()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.CLOUDCAST_PLAYER_ID:
            return cloudcast_player_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.CHROMOTING_ID:
            return chromoting_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.UNNORMALIZABLE_PHONE_NUMBER:
            return unnormalizable_phone_number()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.NOT_KNOWN:
            return not_known()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.ANDROID_ID:
            return android_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.NEARBY_ID:
            return nearby_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.WAZE_ID:
            return waze_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.GUEST:
            return guest()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.MESSAGES_DATA_DONATION:
            return messages_data_donation()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.DUO_CLIP_ID:
            return duo_clip_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.ACCOUNT_ID:
            return account_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.CARRIER_ID:
            return carrier_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.EXTERNAL_PARTNER_ID:
            return external_partner_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.UNAUTHENTICATED_USER_ID:
            return unauthenticated_user_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SUPPORT_CASES_ID:
            return support_cases_id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.FITBIT_P11ID:
            return fitbit_p11id()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.SHORT_PHONE_NUMBER:
            return short_phone_number()
        if self is GoogleInternalCommunicationsInstantmessagingV1IdType.USER_HANDLE:
            return user_handle()
