

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceInfoLogEliminatingLumosProcessor(enum.StrEnum):
    """
    The lumos processor which eliminated this device, if applicable
    """

    UNKNOWN_LUMOS_PROCESSOR = "UNKNOWN_LUMOS_PROCESSOR"
    CAPABILITIES_FILTER = "CAPABILITIES_FILTER"
    DEVICE_ANNOTATION_FILTER = "DEVICE_ANNOTATION_FILTER"
    DEVICE_CONNECTIVITY_FILTER = "DEVICE_CONNECTIVITY_FILTER"
    LOCAL_DEVICE_INCLUSIVENESS_FILTER = "LOCAL_DEVICE_INCLUSIVENESS_FILTER"
    LOCATION_FILTER = "LOCATION_FILTER"
    MEDIA_PLAYBACK_FILTER = "MEDIA_PLAYBACK_FILTER"
    SAFETY_FILTER = "SAFETY_FILTER"
    TRAITS_FILTER = "TRAITS_FILTER"
    DEVICE_TYPE_FILTER = "DEVICE_TYPE_FILTER"
    APP_FILTER = "APP_FILTER"
    HYBRID_DEVICE_PROPERTIES_FILTER = "HYBRID_DEVICE_PROPERTIES_FILTER"
    NEARBY_DEVICE_FILTER = "NEARBY_DEVICE_FILTER"
    DEVICE_ATTRIBUTES_FILTER = "DEVICE_ATTRIBUTES_FILTER"
    LAST_USED_DEVICE_FILTER = "LAST_USED_DEVICE_FILTER"
    DEFAULT_MEDIA_OUTPUT_PROMOTER = "DEFAULT_MEDIA_OUTPUT_PROMOTER"
    DEVICE_GROUP_PROMOTER = "DEVICE_GROUP_PROMOTER"
    LOCAL_DEVICE_PROMOTER = "LOCAL_DEVICE_PROMOTER"
    LOCATION_PROMOTER = "LOCATION_PROMOTER"
    MEDIA_FOCUS_PROMOTER = "MEDIA_FOCUS_PROMOTER"
    MEDIA_PLAYBACK_PROMOTER = "MEDIA_PLAYBACK_PROMOTER"
    SAME_NAME_DEVICE_PROMOTER = "SAME_NAME_DEVICE_PROMOTER"
    PHONE_TARGETING_PROMOTER = "PHONE_TARGETING_PROMOTER"
    TRAITS_PROMOTER = "TRAITS_PROMOTER"
    DEVICE_TYPE_PROMOTER = "DEVICE_TYPE_PROMOTER"
    FEATURE_EXTRACTOR = "FEATURE_EXTRACTOR"
    LABELER = "LABELER"

    def visit(
        self,
        unknown_lumos_processor: typing.Callable[[], T_Result],
        capabilities_filter: typing.Callable[[], T_Result],
        device_annotation_filter: typing.Callable[[], T_Result],
        device_connectivity_filter: typing.Callable[[], T_Result],
        local_device_inclusiveness_filter: typing.Callable[[], T_Result],
        location_filter: typing.Callable[[], T_Result],
        media_playback_filter: typing.Callable[[], T_Result],
        safety_filter: typing.Callable[[], T_Result],
        traits_filter: typing.Callable[[], T_Result],
        device_type_filter: typing.Callable[[], T_Result],
        app_filter: typing.Callable[[], T_Result],
        hybrid_device_properties_filter: typing.Callable[[], T_Result],
        nearby_device_filter: typing.Callable[[], T_Result],
        device_attributes_filter: typing.Callable[[], T_Result],
        last_used_device_filter: typing.Callable[[], T_Result],
        default_media_output_promoter: typing.Callable[[], T_Result],
        device_group_promoter: typing.Callable[[], T_Result],
        local_device_promoter: typing.Callable[[], T_Result],
        location_promoter: typing.Callable[[], T_Result],
        media_focus_promoter: typing.Callable[[], T_Result],
        media_playback_promoter: typing.Callable[[], T_Result],
        same_name_device_promoter: typing.Callable[[], T_Result],
        phone_targeting_promoter: typing.Callable[[], T_Result],
        traits_promoter: typing.Callable[[], T_Result],
        device_type_promoter: typing.Callable[[], T_Result],
        feature_extractor: typing.Callable[[], T_Result],
        labeler: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.UNKNOWN_LUMOS_PROCESSOR:
            return unknown_lumos_processor()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.CAPABILITIES_FILTER:
            return capabilities_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_ANNOTATION_FILTER:
            return device_annotation_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_CONNECTIVITY_FILTER:
            return device_connectivity_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LOCAL_DEVICE_INCLUSIVENESS_FILTER:
            return local_device_inclusiveness_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LOCATION_FILTER:
            return location_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.MEDIA_PLAYBACK_FILTER:
            return media_playback_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.SAFETY_FILTER:
            return safety_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.TRAITS_FILTER:
            return traits_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_TYPE_FILTER:
            return device_type_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.APP_FILTER:
            return app_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.HYBRID_DEVICE_PROPERTIES_FILTER:
            return hybrid_device_properties_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.NEARBY_DEVICE_FILTER:
            return nearby_device_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_ATTRIBUTES_FILTER:
            return device_attributes_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LAST_USED_DEVICE_FILTER:
            return last_used_device_filter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEFAULT_MEDIA_OUTPUT_PROMOTER:
            return default_media_output_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_GROUP_PROMOTER:
            return device_group_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LOCAL_DEVICE_PROMOTER:
            return local_device_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LOCATION_PROMOTER:
            return location_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.MEDIA_FOCUS_PROMOTER:
            return media_focus_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.MEDIA_PLAYBACK_PROMOTER:
            return media_playback_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.SAME_NAME_DEVICE_PROMOTER:
            return same_name_device_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.PHONE_TARGETING_PROMOTER:
            return phone_targeting_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.TRAITS_PROMOTER:
            return traits_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.DEVICE_TYPE_PROMOTER:
            return device_type_promoter()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.FEATURE_EXTRACTOR:
            return feature_extractor()
        if self is AssistantLogsDeviceInfoLogEliminatingLumosProcessor.LABELER:
            return labeler()
