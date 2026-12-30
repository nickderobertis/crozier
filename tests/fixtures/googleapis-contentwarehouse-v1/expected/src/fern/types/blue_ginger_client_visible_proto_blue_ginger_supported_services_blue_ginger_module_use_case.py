

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase(enum.StrEnum):
    UNKNOWN_USE_CASE = "UNKNOWN_USE_CASE"
    OPENING_HOURS = "OPENING_HOURS"
    ON_DEMAND_OPENING_HOURS = "ON_DEMAND_OPENING_HOURS"
    GEO_DATA_EXTRACTION = "GEO_DATA_EXTRACTION"
    OPERATING_MODE_EXTRACTION = "OPERATING_MODE_EXTRACTION"
    RESTAURANT_RESERVATION = "RESTAURANT_RESERVATION"
    MASSAGE_RESERVATION = "MASSAGE_RESERVATION"
    HAIRDRESSER_RESERVATION = "HAIRDRESSER_RESERVATION"
    NAIL_SALON_RESERVATION = "NAIL_SALON_RESERVATION"
    RUNNING_LATE = "RUNNING_LATE"
    FOOD_ORDERING = "FOOD_ORDERING"
    LOCAL_INVENTORY_CHECK = "LOCAL_INVENTORY_CHECK"
    ON_DEMAND_LOCAL_INVENTORY = "ON_DEMAND_LOCAL_INVENTORY"
    WAITLIST = "WAITLIST"
    CHECK_WAIT = "CHECK_WAIT"
    CHEFBOT = "CHEFBOT"
    ADS_CALL_CENTER_AUTHENTICATION = "ADS_CALL_CENTER_AUTHENTICATION"
    PLAYSTORE = "PLAYSTORE"
    TAKING_RESTAURANT_RESERVATIONS = "TAKING_RESTAURANT_RESERVATIONS"
    CALL_CENTER_DEMO = "CALL_CENTER_DEMO"
    ASSISTED_CALL_DEMO = "ASSISTED_CALL_DEMO"
    BUSINESS_OPT_IN = "BUSINESS_OPT_IN"
    CALLJOY_PILOT = "CALLJOY_PILOT"
    ASSISTANT_REMINDERS_DEMO = "ASSISTANT_REMINDERS_DEMO"
    HAPPY_BIRTHDAY = "HAPPY_BIRTHDAY"
    ASSISTED_IVR = "ASSISTED_IVR"
    DUPLEX_FOR_BUSINESS_PILOT = "DUPLEX_FOR_BUSINESS_PILOT"
    SAY_THE_SAME_THING = "SAY_THE_SAME_THING"
    COVID_FAQ = "COVID_FAQ"
    VANCOUVER = "VANCOUVER"
    MEENAPLEX = "MEENAPLEX"
    REMOVED_USE_CASE6 = "REMOVED_USE_CASE_6"
    SEMI_DELEGATED_CALLING = "SEMI_DELEGATED_CALLING"
    HARDWARE_SETUP = "HARDWARE_SETUP"
    DUMDA_BOT = "DUMDA_BOT"
    SMART_REPLY = "SMART_REPLY"
    DUPLEX_ZERO = "DUPLEX_ZERO"
    SPAM_FILTER = "SPAM_FILTER"
    TEXT = "TEXT"
    IVR_CRAWLING = "IVR_CRAWLING"
    VOICEMAIL = "VOICEMAIL"
    INBOUND_SMB = "INBOUND_SMB"
    CCAI_DEMO = "CCAI_DEMO"
    DIALOGFLOW_DELEGATION = "DIALOGFLOW_DELEGATION"
    AD_LEAD_VERIFICATION = "AD_LEAD_VERIFICATION"
    GET_HUMAN = "GET_HUMAN"
    CHECK_INSURANCE_ACCEPTANCE = "CHECK_INSURANCE_ACCEPTANCE"
    FREE_TEXT = "FREE_TEXT"
    SMART_NOTES = "SMART_NOTES"

    def visit(
        self,
        unknown_use_case: typing.Callable[[], T_Result],
        opening_hours: typing.Callable[[], T_Result],
        on_demand_opening_hours: typing.Callable[[], T_Result],
        geo_data_extraction: typing.Callable[[], T_Result],
        operating_mode_extraction: typing.Callable[[], T_Result],
        restaurant_reservation: typing.Callable[[], T_Result],
        massage_reservation: typing.Callable[[], T_Result],
        hairdresser_reservation: typing.Callable[[], T_Result],
        nail_salon_reservation: typing.Callable[[], T_Result],
        running_late: typing.Callable[[], T_Result],
        food_ordering: typing.Callable[[], T_Result],
        local_inventory_check: typing.Callable[[], T_Result],
        on_demand_local_inventory: typing.Callable[[], T_Result],
        waitlist: typing.Callable[[], T_Result],
        check_wait: typing.Callable[[], T_Result],
        chefbot: typing.Callable[[], T_Result],
        ads_call_center_authentication: typing.Callable[[], T_Result],
        playstore: typing.Callable[[], T_Result],
        taking_restaurant_reservations: typing.Callable[[], T_Result],
        call_center_demo: typing.Callable[[], T_Result],
        assisted_call_demo: typing.Callable[[], T_Result],
        business_opt_in: typing.Callable[[], T_Result],
        calljoy_pilot: typing.Callable[[], T_Result],
        assistant_reminders_demo: typing.Callable[[], T_Result],
        happy_birthday: typing.Callable[[], T_Result],
        assisted_ivr: typing.Callable[[], T_Result],
        duplex_for_business_pilot: typing.Callable[[], T_Result],
        say_the_same_thing: typing.Callable[[], T_Result],
        covid_faq: typing.Callable[[], T_Result],
        vancouver: typing.Callable[[], T_Result],
        meenaplex: typing.Callable[[], T_Result],
        removed_use_case6: typing.Callable[[], T_Result],
        semi_delegated_calling: typing.Callable[[], T_Result],
        hardware_setup: typing.Callable[[], T_Result],
        dumda_bot: typing.Callable[[], T_Result],
        smart_reply: typing.Callable[[], T_Result],
        duplex_zero: typing.Callable[[], T_Result],
        spam_filter: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        ivr_crawling: typing.Callable[[], T_Result],
        voicemail: typing.Callable[[], T_Result],
        inbound_smb: typing.Callable[[], T_Result],
        ccai_demo: typing.Callable[[], T_Result],
        dialogflow_delegation: typing.Callable[[], T_Result],
        ad_lead_verification: typing.Callable[[], T_Result],
        get_human: typing.Callable[[], T_Result],
        check_insurance_acceptance: typing.Callable[[], T_Result],
        free_text: typing.Callable[[], T_Result],
        smart_notes: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.UNKNOWN_USE_CASE:
            return unknown_use_case()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.OPENING_HOURS:
            return opening_hours()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ON_DEMAND_OPENING_HOURS
        ):
            return on_demand_opening_hours()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.GEO_DATA_EXTRACTION:
            return geo_data_extraction()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.OPERATING_MODE_EXTRACTION
        ):
            return operating_mode_extraction()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.RESTAURANT_RESERVATION
        ):
            return restaurant_reservation()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.MASSAGE_RESERVATION:
            return massage_reservation()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.HAIRDRESSER_RESERVATION
        ):
            return hairdresser_reservation()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.NAIL_SALON_RESERVATION
        ):
            return nail_salon_reservation()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.RUNNING_LATE:
            return running_late()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.FOOD_ORDERING:
            return food_ordering()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.LOCAL_INVENTORY_CHECK:
            return local_inventory_check()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ON_DEMAND_LOCAL_INVENTORY
        ):
            return on_demand_local_inventory()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.WAITLIST:
            return waitlist()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CHECK_WAIT:
            return check_wait()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CHEFBOT:
            return chefbot()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ADS_CALL_CENTER_AUTHENTICATION
        ):
            return ads_call_center_authentication()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.PLAYSTORE:
            return playstore()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.TAKING_RESTAURANT_RESERVATIONS
        ):
            return taking_restaurant_reservations()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CALL_CENTER_DEMO:
            return call_center_demo()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ASSISTED_CALL_DEMO:
            return assisted_call_demo()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.BUSINESS_OPT_IN:
            return business_opt_in()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CALLJOY_PILOT:
            return calljoy_pilot()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ASSISTANT_REMINDERS_DEMO
        ):
            return assistant_reminders_demo()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.HAPPY_BIRTHDAY:
            return happy_birthday()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.ASSISTED_IVR:
            return assisted_ivr()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.DUPLEX_FOR_BUSINESS_PILOT
        ):
            return duplex_for_business_pilot()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.SAY_THE_SAME_THING:
            return say_the_same_thing()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.COVID_FAQ:
            return covid_faq()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.VANCOUVER:
            return vancouver()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.MEENAPLEX:
            return meenaplex()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.REMOVED_USE_CASE6:
            return removed_use_case6()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.SEMI_DELEGATED_CALLING
        ):
            return semi_delegated_calling()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.HARDWARE_SETUP:
            return hardware_setup()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.DUMDA_BOT:
            return dumda_bot()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.SMART_REPLY:
            return smart_reply()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.DUPLEX_ZERO:
            return duplex_zero()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.SPAM_FILTER:
            return spam_filter()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.TEXT:
            return text()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.IVR_CRAWLING:
            return ivr_crawling()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.VOICEMAIL:
            return voicemail()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.INBOUND_SMB:
            return inbound_smb()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CCAI_DEMO:
            return ccai_demo()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.DIALOGFLOW_DELEGATION:
            return dialogflow_delegation()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.AD_LEAD_VERIFICATION:
            return ad_lead_verification()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.GET_HUMAN:
            return get_human()
        if (
            self
            is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.CHECK_INSURANCE_ACCEPTANCE
        ):
            return check_insurance_acceptance()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.FREE_TEXT:
            return free_text()
        if self is BlueGingerClientVisibleProtoBlueGingerSupportedServicesBlueGingerModuleUseCase.SMART_NOTES:
            return smart_notes()
