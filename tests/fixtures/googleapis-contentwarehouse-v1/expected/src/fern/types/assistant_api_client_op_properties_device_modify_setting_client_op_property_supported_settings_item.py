

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    ABOUT_ME = "ABOUT_ME"
    ACCESSIBILITY = "ACCESSIBILITY"
    ACTIVE_EDGE = "ACTIVE_EDGE"
    ACTIVE_EDGE_SENSITIVITY = "ACTIVE_EDGE_SENSITIVITY"
    ADAPTIVE_BATTERY = "ADAPTIVE_BATTERY"
    ADAPTIVE_BRIGHTNESS = "ADAPTIVE_BRIGHTNESS"
    ADAPTIVE_CHARGING = "ADAPTIVE_CHARGING"
    ADAPTIVE_CONNECTIVITY = "ADAPTIVE_CONNECTIVITY"
    ADAPTIVE_SOUND = "ADAPTIVE_SOUND"
    ADD_ACCOUNT = "ADD_ACCOUNT"
    ADD_BLUETOOTH_DEVICE = "ADD_BLUETOOTH_DEVICE"
    ADD_DEVICE = "ADD_DEVICE"
    ADD_FINGERPRINT = "ADD_FINGERPRINT"
    ADS_TRACKING = "ADS_TRACKING"
    AIRPLANE_MODE = "AIRPLANE_MODE"
    ALARM_VOLUME = "ALARM_VOLUME"
    ALARM_SOUND = "ALARM_SOUND"
    ALLOW_MULTIPLE_USERS = "ALLOW_MULTIPLE_USERS"
    AMBIENT_DISPLAY_ALWAYS_ON = "AMBIENT_DISPLAY_ALWAYS_ON"
    AMBIENT_DISPLAY_NEW_NOTIFICATION = "AMBIENT_DISPLAY_NEW_NOTIFICATION"
    ANDROID_AUTO = "ANDROID_AUTO"
    ANDROID_VERSION = "ANDROID_VERSION"
    APP_BATTERY_USAGE = "APP_BATTERY_USAGE"
    APP_DATA_USAGE = "APP_DATA_USAGE"
    APP_DETAILS = "APP_DETAILS"
    APP_SHORTCUT = "APP_SHORTCUT"
    APPS_NOTIFICATIONS = "APPS_NOTIFICATIONS"
    APPS_STORAGE = "APPS_STORAGE"
    ASSISTANT_ACCOUNT = "ASSISTANT_ACCOUNT"
    ASSISTANT_FACE_MATCH = "ASSISTANT_FACE_MATCH"
    ASSISTANT_LANGUAGE = "ASSISTANT_LANGUAGE"
    ASSISTANT_VOICE_MATCH = "ASSISTANT_VOICE_MATCH"
    AUTO_ROTATE = "AUTO_ROTATE"
    AUTO_ROTATE_FACE_DETECTION = "AUTO_ROTATE_FACE_DETECTION"
    BACKUP = "BACKUP"
    BATTERY_HEALTH = "BATTERY_HEALTH"
    BATTERY_LEVEL = "BATTERY_LEVEL"
    BATTERY_LOW = "BATTERY_LOW"
    BATTERY_PERCENTAGE = "BATTERY_PERCENTAGE"
    BATTERY_PRESENT = "BATTERY_PRESENT"
    BATTERY_SAVER = "BATTERY_SAVER"
    BATTERY_SAVER_SCHEDULE = "BATTERY_SAVER_SCHEDULE"
    BATTERY_SHARE = "BATTERY_SHARE"
    BATTERY_USAGE = "BATTERY_USAGE"
    BIOMETRIC = "BIOMETRIC"
    BLUETOOTH = "BLUETOOTH"
    BLUETOOTH_NAME = "BLUETOOTH_NAME"
    BLUETOOTH_ADDRESS = "BLUETOOTH_ADDRESS"
    BLUETOOTH_SETTINGS = "BLUETOOTH_SETTINGS"
    BRIGHTNESS_LEVEL = "BRIGHTNESS_LEVEL"
    BUBBLES = "BUBBLES"
    CALL_VOLUME = "CALL_VOLUME"
    CAMERA_DOUBLE_TWIST = "CAMERA_DOUBLE_TWIST"
    CAST = "CAST"
    CAR_CRASH_DETECTION = "CAR_CRASH_DETECTION"
    COLOR_INVERSION = "COLOR_INVERSION"
    COLOR_CORRECTION = "COLOR_CORRECTION"
    CONVERSATIONS = "CONVERSATIONS"
    CHARGING_SOUNDS_AND_VIBRATION = "CHARGING_SOUNDS_AND_VIBRATION"
    CHARGING_STATE = "CHARGING_STATE"
    CONNECTED_DEVICES = "CONNECTED_DEVICES"
    CONTACTLESS_PAYMENTS = "CONTACTLESS_PAYMENTS"
    DATA_ROAMING = "DATA_ROAMING"
    DATA_SAVER = "DATA_SAVER"
    DATA_USAGE = "DATA_USAGE"
    DATA_LIMIT = "DATA_LIMIT"
    DATA_LIMIT_LEVEL = "DATA_LIMIT_LEVEL"
    DATA_WARNING = "DATA_WARNING"
    DATA_WARNING_LEVEL = "DATA_WARNING_LEVEL"
    DEFAULT_ALARM_SOUND = "DEFAULT_ALARM_SOUND"
    DEFAULT_NOTIFICATION_SOUND = "DEFAULT_NOTIFICATION_SOUND"
    DEFAULT_APPS = "DEFAULT_APPS"
    DEVELOPER_OPTIONS = "DEVELOPER_OPTIONS"
    DEVICE_ASSISTANT_APP = "DEVICE_ASSISTANT_APP"
    DEVICE_NAME = "DEVICE_NAME"
    DISPLAY_OVER_OTHER_APPS = "DISPLAY_OVER_OTHER_APPS"
    DISPLAY_SIZE = "DISPLAY_SIZE"
    DO_NOT_DISTURB = "DO_NOT_DISTURB"
    DO_NOT_DISTURB_MESSAGES = "DO_NOT_DISTURB_MESSAGES"
    DO_NOT_DISTURB_CALLS = "DO_NOT_DISTURB_CALLS"
    DO_NOT_DISTURB_ALARMS = "DO_NOT_DISTURB_ALARMS"
    DO_NOT_DISTURB_SCHEDULES = "DO_NOT_DISTURB_SCHEDULES"
    DOUBLE_TAP_CHECK_PHONE = "DOUBLE_TAP_CHECK_PHONE"
    DRIVING_MODE = "DRIVING_MODE"
    EARTHQUAKE_ALERTS = "EARTHQUAKE_ALERTS"
    EMERGENCY = "EMERGENCY"
    EMERGENCY_ALERTS = "EMERGENCY_ALERTS"
    EMERGENCY_CONTACTS = "EMERGENCY_CONTACTS"
    EMERGENCY_INFORMATION = "EMERGENCY_INFORMATION"
    ETHERNET_TETHERING = "ETHERNET_TETHERING"
    EXTRA_DIM = "EXTRA_DIM"
    EXTREME_BATTERY_SAVER = "EXTREME_BATTERY_SAVER"
    FACTORY_RESET = "FACTORY_RESET"
    FIND_MY_DEVICE = "FIND_MY_DEVICE"
    FLASHLIGHT = "FLASHLIGHT"
    FOCUS_MODE = "FOCUS_MODE"
    FONT_SIZE = "FONT_SIZE"
    FREE_UP_SPACE = "FREE_UP_SPACE"
    FINGERPRINT_MANAGER = "FINGERPRINT_MANAGER"
    GESTURES = "GESTURES"
    HAPTIC_FEEDBACK_VIBRATION = "HAPTIC_FEEDBACK_VIBRATION"
    HARD_KEYBOARD = "HARD_KEYBOARD"
    HEADS_UP = "HEADS_UP"
    HIGH_REFRESH_RATE = "HIGH_REFRESH_RATE"
    HOT_SPOT = "HOT_SPOT"
    HOTSPOT_TETHERING = "HOTSPOT_TETHERING"
    HOT_WORD = "HOT_WORD"
    HUB_MODE = "HUB_MODE"
    IP_ADDRESS = "IP_ADDRESS"
    IMPROVE_LOCATION_ACCURACY = "IMPROVE_LOCATION_ACCURACY"
    JUMP_TO_CAMERA = "JUMP_TO_CAMERA"
    KEYBOARD_SHORTCUTS = "KEYBOARD_SHORTCUTS"
    LIFT_CHECK_PHONE = "LIFT_CHECK_PHONE"
    LIVE_TRANSLATE = "LIVE_TRANSLATE"
    LOCATION = "LOCATION"
    LOCATION_HISTORY = "LOCATION_HISTORY"
    LOCATION_BLUETOOTH_SCANNING = "LOCATION_BLUETOOTH_SCANNING"
    LOCATION_WIFI_SCANNING = "LOCATION_WIFI_SCANNING"
    LOCK_SCREEN = "LOCK_SCREEN"
    LOCK_SCREEN_DEVICE_CONTROLS = "LOCK_SCREEN_DEVICE_CONTROLS"
    LOCK_SCREEN_WALLET = "LOCK_SCREEN_WALLET"
    MAC_ADDRESS = "MAC_ADDRESS"
    MAGNIFICATION = "MAGNIFICATION"
    MAGNIFY_BUTTON = "MAGNIFY_BUTTON"
    MAGNIFY_TRIPLE_TAP = "MAGNIFY_TRIPLE_TAP"
    MANIFY_BUTTON = "MANIFY_BUTTON"
    MANIFY_TRIPLE_TAP = "MANIFY_TRIPLE_TAP"
    MEDIA = "MEDIA"
    MEDIA_VOLUME = "MEDIA_VOLUME"
    MICROPHONE_ACCESS = "MICROPHONE_ACCESS"
    MOBILE = "MOBILE"
    MOBILE_DATA = "MOBILE_DATA"
    MUSIC = "MUSIC"
    MUTE_MODE = "MUTE_MODE"
    NETWORK = "NETWORK"
    NETWORK_RESET = "NETWORK_RESET"
    NFC = "NFC"
    NIGHT_LIGHT_INTENSITY = "NIGHT_LIGHT_INTENSITY"
    NIGHT_LIGHT_SWITCH = "NIGHT_LIGHT_SWITCH"
    NIGHT_MODE = "NIGHT_MODE"
    NOTIFICATION_BADGE = "NOTIFICATION_BADGE"
    NOTIFICATION_SOUND = "NOTIFICATION_SOUND"
    NOTIFICATION_ON_SCREEN = "NOTIFICATION_ON_SCREEN"
    NOTIFICATION_HISTORY = "NOTIFICATION_HISTORY"
    NOTIFY_FOR_PUBLIC_NETWORKS = "NOTIFY_FOR_PUBLIC_NETWORKS"
    ONEHANDED_MODE = "ONEHANDED_MODE"
    OS_VERSION = "OS_VERSION"
    PASSWORD = "PASSWORD"
    PERMISSION_MANAGER = "PERMISSION_MANAGER"
    PERMISSION_USAGE = "PERMISSION_USAGE"
    PERSONALIZATION = "PERSONALIZATION"
    PRINTING = "PRINTING"
    PHONE_NUMBER = "PHONE_NUMBER"
    PICTURE_IN_PICTURE = "PICTURE_IN_PICTURE"
    POINTER_SPEED = "POINTER_SPEED"
    POWER_MENU = "POWER_MENU"
    REMINDERS = "REMINDERS"
    REQUIRE_DEVICE_UNLOCK_FOR_NFC = "REQUIRE_DEVICE_UNLOCK_FOR_NFC"
    RINGTONE = "RINGTONE"
    RING_VOLUME = "RING_VOLUME"
    NEARBY_DEVICES_SCANNING = "NEARBY_DEVICES_SCANNING"
    NEARBY_SHARE = "NEARBY_SHARE"
    SCREEN_LOCKING_SOUND = "SCREEN_LOCKING_SOUND"
    SCREEN_MAGNIFICATION = "SCREEN_MAGNIFICATION"
    SCREEN_TIMEOUT = "SCREEN_TIMEOUT"
    SCREEN_LOCK = "SCREEN_LOCK"
    SCREEN_SAVER = "SCREEN_SAVER"
    SELECT_TO_SPEAK = "SELECT_TO_SPEAK"
    SET_TIME_AUTOMATICALLY = "SET_TIME_AUTOMATICALLY"
    SET_TIME_ZONE_AUTOMATICALLY = "SET_TIME_ZONE_AUTOMATICALLY"
    SETTINGS = "SETTINGS"
    SIM = "SIM"
    SIM_MANAGER = "SIM_MANAGER"
    SPEECH_RATE = "SPEECH_RATE"
    STORAGE_USAGE = "STORAGE_USAGE"
    SWIPE_FOR_NOTIFICATION = "SWIPE_FOR_NOTIFICATION"
    SWITCH_ACCESS = "SWITCH_ACCESS"
    SYSTEM_UPDATE = "SYSTEM_UPDATE"
    SYSTEM_UPDATES = "SYSTEM_UPDATES"
    SYSTEM_NAVIGATION = "SYSTEM_NAVIGATION"
    SYSTEM_NAVIGATION_GESTURES = "SYSTEM_NAVIGATION_GESTURES"
    SYSTEM_NAVIGATION_BUTTONS = "SYSTEM_NAVIGATION_BUTTONS"
    TALKBACK_PASSWORDS = "TALKBACK_PASSWORDS"
    TEXT_TO_SPEECH = "TEXT_TO_SPEECH"
    TIME_ZONE = "TIME_ZONE"
    UNUSED_APPS = "UNUSED_APPS"
    USB = "USB"
    USB_TETHERING = "USB_TETHERING"
    VERBOSE_TTS = "VERBOSE_TTS"
    VIBRATE = "VIBRATE"
    VIBRATION = "VIBRATION"
    VIBRATION_MODE = "VIBRATION_MODE"
    VOICE = "VOICE"
    VOLUME_LEVEL = "VOLUME_LEVEL"
    WAKE_SCREEN_FOR_NOTIFICATIONS = "WAKE_SCREEN_FOR_NOTIFICATIONS"
    WALLPAPERS = "WALLPAPERS"
    WEBVIEW = "WEBVIEW"
    WIFI = "WIFI"
    WIFI_ADD_NETWORK = "WIFI_ADD_NETWORK"
    WIFI_ADD_NETWORK_QR_CODE = "WIFI_ADD_NETWORK_QR_CODE"
    WIFI_CALLING = "WIFI_CALLING"
    WIFI_HOTSPOT = "WIFI_HOTSPOT"
    ACCESSIBILITY_SELECT_TO_SPEAK = "ACCESSIBILITY_SELECT_TO_SPEAK"
    CRISIS_ALERTS = "CRISIS_ALERTS"
    REGULATORY_LABELS = "REGULATORY_LABELS"
    SEND_FEEDBACK = "SEND_FEEDBACK"
    OS_BUILD_NUMBER = "OS_BUILD_NUMBER"
    ACCESSIBILITY_SHORTCUTS = "ACCESSIBILITY_SHORTCUTS"
    ACCESSIBILITY_MENU = "ACCESSIBILITY_MENU"
    ACCESSIBILITY_SOUND_AMPLIFIER = "ACCESSIBILITY_SOUND_AMPLIFIER"
    ACCESSIBILITY_LIVE_TRANSCRIBE = "ACCESSIBILITY_LIVE_TRANSCRIBE"
    ACCESSIBILITY_SOUND_NOTIFICATIONS = "ACCESSIBILITY_SOUND_NOTIFICATIONS"
    ACCESSIBILITY_TALKBACK = "ACCESSIBILITY_TALKBACK"
    ACCESSIBILITY_TIMEOUT = "ACCESSIBILITY_TIMEOUT"
    CAMERA_SETTINGS = "CAMERA_SETTINGS"
    BATTERY_SAVER_TOGGLE = "BATTERY_SAVER_TOGGLE"
    COVID_NOTIFICATIONS = "COVID_NOTIFICATIONS"
    APP_LOCATION = "APP_LOCATION"
    LOCATION_SERVICES = "LOCATION_SERVICES"
    PRIVATE_DNS = "PRIVATE_DNS"
    UNRESTRICTED_DATA = "UNRESTRICTED_DATA"
    PREFERRED_NETWORK = "PREFERRED_NETWORK"
    NETWORK_PREFERENCES = "NETWORK_PREFERENCES"
    PASSWORDS_AND_ACCOUNTS = "PASSWORDS_AND_ACCOUNTS"
    PRIVACY_DASHBOARD = "PRIVACY_DASHBOARD"
    MORE_SECURITY = "MORE_SECURITY"
    APP_PINNING = "APP_PINNING"
    CONFIRM_SIM_DELETION = "CONFIRM_SIM_DELETION"
    ENCRYPT_PHONE = "ENCRYPT_PHONE"
    FACE_UNLOCK = "FACE_UNLOCK"
    INSTALL_UNKNOWN_APPS = "INSTALL_UNKNOWN_APPS"
    NOW_PLAYING = "NOW_PLAYING"
    STAY_AWAKE = "STAY_AWAKE"
    ASSISTANT_VOICE = "ASSISTANT_VOICE"
    RESET_BLUETOOTH_WIFI = "RESET_BLUETOOTH_WIFI"
    DEFAULT_PHONE_APP = "DEFAULT_PHONE_APP"
    GOOGLE_ACCOUNT = "GOOGLE_ACCOUNT"
    ACCESSIBILITY_CAPTION_SIZE_AND_STYLE = "ACCESSIBILITY_CAPTION_SIZE_AND_STYLE"
    ACCESSIBILITY_CAPTION_STYLE = "ACCESSIBILITY_CAPTION_STYLE"
    ACCESSIBILITY_CAPTION_TEXT = "ACCESSIBILITY_CAPTION_TEXT"
    ACCESSIBILITY_CAPTION_PREFERENCES = "ACCESSIBILITY_CAPTION_PREFERENCES"
    ACCESSIBILITY_COLOR_AND_MOTION = "ACCESSIBILITY_COLOR_AND_MOTION"
    ACCESSIBILITY_BOLD_TEXT = "ACCESSIBILITY_BOLD_TEXT"
    LIVE_CAPTION = "LIVE_CAPTION"
    POWER_BUTTON_ENDS_CALL = "POWER_BUTTON_ENDS_CALL"
    TOUCH_AND_HOLD_DELAY = "TOUCH_AND_HOLD_DELAY"
    ACCESSIBILITY_VOICE_ACCESS = "ACCESSIBILITY_VOICE_ACCESS"
    SMS_PERMISSIONS = "SMS_PERMISSIONS"
    SPECIAL_APP_ACCESS = "SPECIAL_APP_ACCESS"
    DARK_THEME_SCHEDULE = "DARK_THEME_SCHEDULE"
    LOCK_SCREEN_TEXT = "LOCK_SCREEN_TEXT"
    NIGHT_LIGHT_SCHEDULE = "NIGHT_LIGHT_SCHEDULE"
    AUTOFILL = "AUTOFILL"
    USAGE_AND_DIAGNOSTICS = "USAGE_AND_DIAGNOSTICS"
    SENSITIVE_NOTIFICATIONS = "SENSITIVE_NOTIFICATIONS"
    ENCRYPTION_AND_CREDENTIALS = "ENCRYPTION_AND_CREDENTIALS"
    SPACIAL_AUDIO = "SPACIAL_AUDIO"
    RESET_OPTIONS = "RESET_OPTIONS"
    QUICK_TAP = "QUICK_TAP"
    TIPS_AND_SUPPORT = "TIPS_AND_SUPPORT"
    SCREEN_ATTENTION = "SCREEN_ATTENTION"
    BLUETOOTH_TETHERING = "BLUETOOTH_TETHERING"
    ALL_APPS = "ALL_APPS"
    EXTEND_UNLOCK = "EXTEND_UNLOCK"
    CLEAR_CALLING = "CLEAR_CALLING"
    GOOGLE_SETTINGS = "GOOGLE_SETTINGS"
    APP_LANGUAGES = "APP_LANGUAGES"
    SIM_STATUS = "SIM_STATUS"
    MICROPHONE_PERMISSIONS = "MICROPHONE_PERMISSIONS"
    GOOGLE_PLAY_UPDATE = "GOOGLE_PLAY_UPDATE"
    ADD_GOOGLE_ACCOUNT = "ADD_GOOGLE_ACCOUNT"
    ASSISTANT_SPOKEN_NOTIFICATIONS = "ASSISTANT_SPOKEN_NOTIFICATIONS"
    ABOUT_PHONE = "ABOUT_PHONE"
    ACCOUNTS = "ACCOUNTS"
    APPLICATION = "APPLICATION"
    ASSISTANT = "ASSISTANT"
    AUDIO = "AUDIO"
    BATTERY = "BATTERY"
    BELL_SCHEDULE = "BELL_SCHEDULE"
    CONTINUED_CONVERSATION = "CONTINUED_CONVERSATION"
    DATE_TIME = "DATE_TIME"
    DARK_THEME = "DARK_THEME"
    DEVICE_INFO = "DEVICE_INFO"
    DICTIONARY = "DICTIONARY"
    DIGITAL_WELLBEING = "DIGITAL_WELLBEING"
    DISPLAY = "DISPLAY"
    LANGUAGE = "LANGUAGE"
    NIGHT_LIGHT = "NIGHT_LIGHT"
    NOTIFICATION = "NOTIFICATION"
    NOTIFICATION_VOLUME = "NOTIFICATION_VOLUME"
    PHONE_RINGTONE = "PHONE_RINGTONE"
    PRIVACY = "PRIVACY"
    ROAMING = "ROAMING"
    ROUTINES = "ROUTINES"
    SEARCH = "SEARCH"
    SECURITY = "SECURITY"
    SOUND = "SOUND"
    SPELL_CHECKER = "SPELL_CHECKER"
    SYSTEM = "SYSTEM"
    STORAGE = "STORAGE"
    VPN = "VPN"
    AUTOCLICK = "AUTOCLICK"
    CARET_HIGHLIGHT = "CARET_HIGHLIGHT"
    CHROMEVOX = "CHROMEVOX"
    CURSOR_HIGHLIGHT = "CURSOR_HIGHLIGHT"
    DOCKED_MAGNIFIER = "DOCKED_MAGNIFIER"
    FOCUS_HIGHLIGHT = "FOCUS_HIGHLIGHT"
    FULLSCREEN_MAGNIFIER = "FULLSCREEN_MAGNIFIER"
    HIGH_CONTRAST_MODE = "HIGH_CONTRAST_MODE"
    LARGE_CURSOR = "LARGE_CURSOR"
    MONO_AUDIO = "MONO_AUDIO"
    STICKY_KEYS = "STICKY_KEYS"
    TAP_DRAGGING = "TAP_DRAGGING"
    VIRTUAL_KEYBOARD = "VIRTUAL_KEYBOARD"
    WEARABLE_AMBIENT = "WEARABLE_AMBIENT"
    WEARABLE_NOISE_CANCELLATION = "WEARABLE_NOISE_CANCELLATION"
    WEARABLE_TOUCH_CONTROLS = "WEARABLE_TOUCH_CONTROLS"
    RAISE_TO_TALK = "RAISE_TO_TALK"
    BEDTIME_MODE = "BEDTIME_MODE"
    THEATER_MODE = "THEATER_MODE"
    TOUCH_LOCK = "TOUCH_LOCK"
    PRESS_AND_HOLD = "PRESS_AND_HOLD"
    WATCH_FACE = "WATCH_FACE"
    NOTIFICATION_ANNOUNCEMENT = "NOTIFICATION_ANNOUNCEMENT"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        about_me: typing.Callable[[], T_Result],
        accessibility: typing.Callable[[], T_Result],
        active_edge: typing.Callable[[], T_Result],
        active_edge_sensitivity: typing.Callable[[], T_Result],
        adaptive_battery: typing.Callable[[], T_Result],
        adaptive_brightness: typing.Callable[[], T_Result],
        adaptive_charging: typing.Callable[[], T_Result],
        adaptive_connectivity: typing.Callable[[], T_Result],
        adaptive_sound: typing.Callable[[], T_Result],
        add_account: typing.Callable[[], T_Result],
        add_bluetooth_device: typing.Callable[[], T_Result],
        add_device: typing.Callable[[], T_Result],
        add_fingerprint: typing.Callable[[], T_Result],
        ads_tracking: typing.Callable[[], T_Result],
        airplane_mode: typing.Callable[[], T_Result],
        alarm_volume: typing.Callable[[], T_Result],
        alarm_sound: typing.Callable[[], T_Result],
        allow_multiple_users: typing.Callable[[], T_Result],
        ambient_display_always_on: typing.Callable[[], T_Result],
        ambient_display_new_notification: typing.Callable[[], T_Result],
        android_auto: typing.Callable[[], T_Result],
        android_version: typing.Callable[[], T_Result],
        app_battery_usage: typing.Callable[[], T_Result],
        app_data_usage: typing.Callable[[], T_Result],
        app_details: typing.Callable[[], T_Result],
        app_shortcut: typing.Callable[[], T_Result],
        apps_notifications: typing.Callable[[], T_Result],
        apps_storage: typing.Callable[[], T_Result],
        assistant_account: typing.Callable[[], T_Result],
        assistant_face_match: typing.Callable[[], T_Result],
        assistant_language: typing.Callable[[], T_Result],
        assistant_voice_match: typing.Callable[[], T_Result],
        auto_rotate: typing.Callable[[], T_Result],
        auto_rotate_face_detection: typing.Callable[[], T_Result],
        backup: typing.Callable[[], T_Result],
        battery_health: typing.Callable[[], T_Result],
        battery_level: typing.Callable[[], T_Result],
        battery_low: typing.Callable[[], T_Result],
        battery_percentage: typing.Callable[[], T_Result],
        battery_present: typing.Callable[[], T_Result],
        battery_saver: typing.Callable[[], T_Result],
        battery_saver_schedule: typing.Callable[[], T_Result],
        battery_share: typing.Callable[[], T_Result],
        battery_usage: typing.Callable[[], T_Result],
        biometric: typing.Callable[[], T_Result],
        bluetooth: typing.Callable[[], T_Result],
        bluetooth_name: typing.Callable[[], T_Result],
        bluetooth_address: typing.Callable[[], T_Result],
        bluetooth_settings: typing.Callable[[], T_Result],
        brightness_level: typing.Callable[[], T_Result],
        bubbles: typing.Callable[[], T_Result],
        call_volume: typing.Callable[[], T_Result],
        camera_double_twist: typing.Callable[[], T_Result],
        cast: typing.Callable[[], T_Result],
        car_crash_detection: typing.Callable[[], T_Result],
        color_inversion: typing.Callable[[], T_Result],
        color_correction: typing.Callable[[], T_Result],
        conversations: typing.Callable[[], T_Result],
        charging_sounds_and_vibration: typing.Callable[[], T_Result],
        charging_state: typing.Callable[[], T_Result],
        connected_devices: typing.Callable[[], T_Result],
        contactless_payments: typing.Callable[[], T_Result],
        data_roaming: typing.Callable[[], T_Result],
        data_saver: typing.Callable[[], T_Result],
        data_usage: typing.Callable[[], T_Result],
        data_limit: typing.Callable[[], T_Result],
        data_limit_level: typing.Callable[[], T_Result],
        data_warning: typing.Callable[[], T_Result],
        data_warning_level: typing.Callable[[], T_Result],
        default_alarm_sound: typing.Callable[[], T_Result],
        default_notification_sound: typing.Callable[[], T_Result],
        default_apps: typing.Callable[[], T_Result],
        developer_options: typing.Callable[[], T_Result],
        device_assistant_app: typing.Callable[[], T_Result],
        device_name: typing.Callable[[], T_Result],
        display_over_other_apps: typing.Callable[[], T_Result],
        display_size: typing.Callable[[], T_Result],
        do_not_disturb: typing.Callable[[], T_Result],
        do_not_disturb_messages: typing.Callable[[], T_Result],
        do_not_disturb_calls: typing.Callable[[], T_Result],
        do_not_disturb_alarms: typing.Callable[[], T_Result],
        do_not_disturb_schedules: typing.Callable[[], T_Result],
        double_tap_check_phone: typing.Callable[[], T_Result],
        driving_mode: typing.Callable[[], T_Result],
        earthquake_alerts: typing.Callable[[], T_Result],
        emergency: typing.Callable[[], T_Result],
        emergency_alerts: typing.Callable[[], T_Result],
        emergency_contacts: typing.Callable[[], T_Result],
        emergency_information: typing.Callable[[], T_Result],
        ethernet_tethering: typing.Callable[[], T_Result],
        extra_dim: typing.Callable[[], T_Result],
        extreme_battery_saver: typing.Callable[[], T_Result],
        factory_reset: typing.Callable[[], T_Result],
        find_my_device: typing.Callable[[], T_Result],
        flashlight: typing.Callable[[], T_Result],
        focus_mode: typing.Callable[[], T_Result],
        font_size: typing.Callable[[], T_Result],
        free_up_space: typing.Callable[[], T_Result],
        fingerprint_manager: typing.Callable[[], T_Result],
        gestures: typing.Callable[[], T_Result],
        haptic_feedback_vibration: typing.Callable[[], T_Result],
        hard_keyboard: typing.Callable[[], T_Result],
        heads_up: typing.Callable[[], T_Result],
        high_refresh_rate: typing.Callable[[], T_Result],
        hot_spot: typing.Callable[[], T_Result],
        hotspot_tethering: typing.Callable[[], T_Result],
        hot_word: typing.Callable[[], T_Result],
        hub_mode: typing.Callable[[], T_Result],
        ip_address: typing.Callable[[], T_Result],
        improve_location_accuracy: typing.Callable[[], T_Result],
        jump_to_camera: typing.Callable[[], T_Result],
        keyboard_shortcuts: typing.Callable[[], T_Result],
        lift_check_phone: typing.Callable[[], T_Result],
        live_translate: typing.Callable[[], T_Result],
        location: typing.Callable[[], T_Result],
        location_history: typing.Callable[[], T_Result],
        location_bluetooth_scanning: typing.Callable[[], T_Result],
        location_wifi_scanning: typing.Callable[[], T_Result],
        lock_screen: typing.Callable[[], T_Result],
        lock_screen_device_controls: typing.Callable[[], T_Result],
        lock_screen_wallet: typing.Callable[[], T_Result],
        mac_address: typing.Callable[[], T_Result],
        magnification: typing.Callable[[], T_Result],
        magnify_button: typing.Callable[[], T_Result],
        magnify_triple_tap: typing.Callable[[], T_Result],
        manify_button: typing.Callable[[], T_Result],
        manify_triple_tap: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        media_volume: typing.Callable[[], T_Result],
        microphone_access: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        mobile_data: typing.Callable[[], T_Result],
        music: typing.Callable[[], T_Result],
        mute_mode: typing.Callable[[], T_Result],
        network: typing.Callable[[], T_Result],
        network_reset: typing.Callable[[], T_Result],
        nfc: typing.Callable[[], T_Result],
        night_light_intensity: typing.Callable[[], T_Result],
        night_light_switch: typing.Callable[[], T_Result],
        night_mode: typing.Callable[[], T_Result],
        notification_badge: typing.Callable[[], T_Result],
        notification_sound: typing.Callable[[], T_Result],
        notification_on_screen: typing.Callable[[], T_Result],
        notification_history: typing.Callable[[], T_Result],
        notify_for_public_networks: typing.Callable[[], T_Result],
        onehanded_mode: typing.Callable[[], T_Result],
        os_version: typing.Callable[[], T_Result],
        password: typing.Callable[[], T_Result],
        permission_manager: typing.Callable[[], T_Result],
        permission_usage: typing.Callable[[], T_Result],
        personalization: typing.Callable[[], T_Result],
        printing: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        picture_in_picture: typing.Callable[[], T_Result],
        pointer_speed: typing.Callable[[], T_Result],
        power_menu: typing.Callable[[], T_Result],
        reminders: typing.Callable[[], T_Result],
        require_device_unlock_for_nfc: typing.Callable[[], T_Result],
        ringtone: typing.Callable[[], T_Result],
        ring_volume: typing.Callable[[], T_Result],
        nearby_devices_scanning: typing.Callable[[], T_Result],
        nearby_share: typing.Callable[[], T_Result],
        screen_locking_sound: typing.Callable[[], T_Result],
        screen_magnification: typing.Callable[[], T_Result],
        screen_timeout: typing.Callable[[], T_Result],
        screen_lock: typing.Callable[[], T_Result],
        screen_saver: typing.Callable[[], T_Result],
        select_to_speak: typing.Callable[[], T_Result],
        set_time_automatically: typing.Callable[[], T_Result],
        set_time_zone_automatically: typing.Callable[[], T_Result],
        settings: typing.Callable[[], T_Result],
        sim: typing.Callable[[], T_Result],
        sim_manager: typing.Callable[[], T_Result],
        speech_rate: typing.Callable[[], T_Result],
        storage_usage: typing.Callable[[], T_Result],
        swipe_for_notification: typing.Callable[[], T_Result],
        switch_access: typing.Callable[[], T_Result],
        system_update: typing.Callable[[], T_Result],
        system_updates: typing.Callable[[], T_Result],
        system_navigation: typing.Callable[[], T_Result],
        system_navigation_gestures: typing.Callable[[], T_Result],
        system_navigation_buttons: typing.Callable[[], T_Result],
        talkback_passwords: typing.Callable[[], T_Result],
        text_to_speech: typing.Callable[[], T_Result],
        time_zone: typing.Callable[[], T_Result],
        unused_apps: typing.Callable[[], T_Result],
        usb: typing.Callable[[], T_Result],
        usb_tethering: typing.Callable[[], T_Result],
        verbose_tts: typing.Callable[[], T_Result],
        vibrate: typing.Callable[[], T_Result],
        vibration: typing.Callable[[], T_Result],
        vibration_mode: typing.Callable[[], T_Result],
        voice: typing.Callable[[], T_Result],
        volume_level: typing.Callable[[], T_Result],
        wake_screen_for_notifications: typing.Callable[[], T_Result],
        wallpapers: typing.Callable[[], T_Result],
        webview: typing.Callable[[], T_Result],
        wifi: typing.Callable[[], T_Result],
        wifi_add_network: typing.Callable[[], T_Result],
        wifi_add_network_qr_code: typing.Callable[[], T_Result],
        wifi_calling: typing.Callable[[], T_Result],
        wifi_hotspot: typing.Callable[[], T_Result],
        accessibility_select_to_speak: typing.Callable[[], T_Result],
        crisis_alerts: typing.Callable[[], T_Result],
        regulatory_labels: typing.Callable[[], T_Result],
        send_feedback: typing.Callable[[], T_Result],
        os_build_number: typing.Callable[[], T_Result],
        accessibility_shortcuts: typing.Callable[[], T_Result],
        accessibility_menu: typing.Callable[[], T_Result],
        accessibility_sound_amplifier: typing.Callable[[], T_Result],
        accessibility_live_transcribe: typing.Callable[[], T_Result],
        accessibility_sound_notifications: typing.Callable[[], T_Result],
        accessibility_talkback: typing.Callable[[], T_Result],
        accessibility_timeout: typing.Callable[[], T_Result],
        camera_settings: typing.Callable[[], T_Result],
        battery_saver_toggle: typing.Callable[[], T_Result],
        covid_notifications: typing.Callable[[], T_Result],
        app_location: typing.Callable[[], T_Result],
        location_services: typing.Callable[[], T_Result],
        private_dns: typing.Callable[[], T_Result],
        unrestricted_data: typing.Callable[[], T_Result],
        preferred_network: typing.Callable[[], T_Result],
        network_preferences: typing.Callable[[], T_Result],
        passwords_and_accounts: typing.Callable[[], T_Result],
        privacy_dashboard: typing.Callable[[], T_Result],
        more_security: typing.Callable[[], T_Result],
        app_pinning: typing.Callable[[], T_Result],
        confirm_sim_deletion: typing.Callable[[], T_Result],
        encrypt_phone: typing.Callable[[], T_Result],
        face_unlock: typing.Callable[[], T_Result],
        install_unknown_apps: typing.Callable[[], T_Result],
        now_playing: typing.Callable[[], T_Result],
        stay_awake: typing.Callable[[], T_Result],
        assistant_voice: typing.Callable[[], T_Result],
        reset_bluetooth_wifi: typing.Callable[[], T_Result],
        default_phone_app: typing.Callable[[], T_Result],
        google_account: typing.Callable[[], T_Result],
        accessibility_caption_size_and_style: typing.Callable[[], T_Result],
        accessibility_caption_style: typing.Callable[[], T_Result],
        accessibility_caption_text: typing.Callable[[], T_Result],
        accessibility_caption_preferences: typing.Callable[[], T_Result],
        accessibility_color_and_motion: typing.Callable[[], T_Result],
        accessibility_bold_text: typing.Callable[[], T_Result],
        live_caption: typing.Callable[[], T_Result],
        power_button_ends_call: typing.Callable[[], T_Result],
        touch_and_hold_delay: typing.Callable[[], T_Result],
        accessibility_voice_access: typing.Callable[[], T_Result],
        sms_permissions: typing.Callable[[], T_Result],
        special_app_access: typing.Callable[[], T_Result],
        dark_theme_schedule: typing.Callable[[], T_Result],
        lock_screen_text: typing.Callable[[], T_Result],
        night_light_schedule: typing.Callable[[], T_Result],
        autofill: typing.Callable[[], T_Result],
        usage_and_diagnostics: typing.Callable[[], T_Result],
        sensitive_notifications: typing.Callable[[], T_Result],
        encryption_and_credentials: typing.Callable[[], T_Result],
        spacial_audio: typing.Callable[[], T_Result],
        reset_options: typing.Callable[[], T_Result],
        quick_tap: typing.Callable[[], T_Result],
        tips_and_support: typing.Callable[[], T_Result],
        screen_attention: typing.Callable[[], T_Result],
        bluetooth_tethering: typing.Callable[[], T_Result],
        all_apps: typing.Callable[[], T_Result],
        extend_unlock: typing.Callable[[], T_Result],
        clear_calling: typing.Callable[[], T_Result],
        google_settings: typing.Callable[[], T_Result],
        app_languages: typing.Callable[[], T_Result],
        sim_status: typing.Callable[[], T_Result],
        microphone_permissions: typing.Callable[[], T_Result],
        google_play_update: typing.Callable[[], T_Result],
        add_google_account: typing.Callable[[], T_Result],
        assistant_spoken_notifications: typing.Callable[[], T_Result],
        about_phone: typing.Callable[[], T_Result],
        accounts: typing.Callable[[], T_Result],
        application: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        battery: typing.Callable[[], T_Result],
        bell_schedule: typing.Callable[[], T_Result],
        continued_conversation: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        dark_theme: typing.Callable[[], T_Result],
        device_info: typing.Callable[[], T_Result],
        dictionary: typing.Callable[[], T_Result],
        digital_wellbeing: typing.Callable[[], T_Result],
        display: typing.Callable[[], T_Result],
        language: typing.Callable[[], T_Result],
        night_light: typing.Callable[[], T_Result],
        notification: typing.Callable[[], T_Result],
        notification_volume: typing.Callable[[], T_Result],
        phone_ringtone: typing.Callable[[], T_Result],
        privacy: typing.Callable[[], T_Result],
        roaming: typing.Callable[[], T_Result],
        routines: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
        sound: typing.Callable[[], T_Result],
        spell_checker: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        storage: typing.Callable[[], T_Result],
        vpn: typing.Callable[[], T_Result],
        autoclick: typing.Callable[[], T_Result],
        caret_highlight: typing.Callable[[], T_Result],
        chromevox: typing.Callable[[], T_Result],
        cursor_highlight: typing.Callable[[], T_Result],
        docked_magnifier: typing.Callable[[], T_Result],
        focus_highlight: typing.Callable[[], T_Result],
        fullscreen_magnifier: typing.Callable[[], T_Result],
        high_contrast_mode: typing.Callable[[], T_Result],
        large_cursor: typing.Callable[[], T_Result],
        mono_audio: typing.Callable[[], T_Result],
        sticky_keys: typing.Callable[[], T_Result],
        tap_dragging: typing.Callable[[], T_Result],
        virtual_keyboard: typing.Callable[[], T_Result],
        wearable_ambient: typing.Callable[[], T_Result],
        wearable_noise_cancellation: typing.Callable[[], T_Result],
        wearable_touch_controls: typing.Callable[[], T_Result],
        raise_to_talk: typing.Callable[[], T_Result],
        bedtime_mode: typing.Callable[[], T_Result],
        theater_mode: typing.Callable[[], T_Result],
        touch_lock: typing.Callable[[], T_Result],
        press_and_hold: typing.Callable[[], T_Result],
        watch_face: typing.Callable[[], T_Result],
        notification_announcement: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.UNSPECIFIED:
            return unspecified()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ABOUT_ME:
            return about_me()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY:
            return accessibility()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACTIVE_EDGE:
            return active_edge()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACTIVE_EDGE_SENSITIVITY
        ):
            return active_edge_sensitivity()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADAPTIVE_BATTERY
        ):
            return adaptive_battery()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADAPTIVE_BRIGHTNESS
        ):
            return adaptive_brightness()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADAPTIVE_CHARGING
        ):
            return adaptive_charging()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADAPTIVE_CONNECTIVITY
        ):
            return adaptive_connectivity()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADAPTIVE_SOUND
        ):
            return adaptive_sound()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADD_ACCOUNT:
            return add_account()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADD_BLUETOOTH_DEVICE
        ):
            return add_bluetooth_device()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADD_DEVICE:
            return add_device()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADD_FINGERPRINT
        ):
            return add_fingerprint()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADS_TRACKING:
            return ads_tracking()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AIRPLANE_MODE:
            return airplane_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ALARM_VOLUME:
            return alarm_volume()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ALARM_SOUND:
            return alarm_sound()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ALLOW_MULTIPLE_USERS
        ):
            return allow_multiple_users()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AMBIENT_DISPLAY_ALWAYS_ON
        ):
            return ambient_display_always_on()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AMBIENT_DISPLAY_NEW_NOTIFICATION
        ):
            return ambient_display_new_notification()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ANDROID_AUTO:
            return android_auto()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ANDROID_VERSION
        ):
            return android_version()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_BATTERY_USAGE
        ):
            return app_battery_usage()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_DATA_USAGE
        ):
            return app_data_usage()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_DETAILS:
            return app_details()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_SHORTCUT:
            return app_shortcut()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APPS_NOTIFICATIONS
        ):
            return apps_notifications()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APPS_STORAGE:
            return apps_storage()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_ACCOUNT
        ):
            return assistant_account()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_FACE_MATCH
        ):
            return assistant_face_match()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_LANGUAGE
        ):
            return assistant_language()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_VOICE_MATCH
        ):
            return assistant_voice_match()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AUTO_ROTATE:
            return auto_rotate()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AUTO_ROTATE_FACE_DETECTION
        ):
            return auto_rotate_face_detection()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BACKUP:
            return backup()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_HEALTH
        ):
            return battery_health()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_LEVEL:
            return battery_level()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_LOW:
            return battery_low()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_PERCENTAGE
        ):
            return battery_percentage()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_PRESENT
        ):
            return battery_present()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_SAVER:
            return battery_saver()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_SAVER_SCHEDULE
        ):
            return battery_saver_schedule()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_SHARE:
            return battery_share()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_USAGE:
            return battery_usage()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BIOMETRIC:
            return biometric()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BLUETOOTH:
            return bluetooth()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BLUETOOTH_NAME
        ):
            return bluetooth_name()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BLUETOOTH_ADDRESS
        ):
            return bluetooth_address()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BLUETOOTH_SETTINGS
        ):
            return bluetooth_settings()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BRIGHTNESS_LEVEL
        ):
            return brightness_level()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BUBBLES:
            return bubbles()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CALL_VOLUME:
            return call_volume()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CAMERA_DOUBLE_TWIST
        ):
            return camera_double_twist()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CAST:
            return cast()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CAR_CRASH_DETECTION
        ):
            return car_crash_detection()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.COLOR_INVERSION
        ):
            return color_inversion()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.COLOR_CORRECTION
        ):
            return color_correction()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CONVERSATIONS:
            return conversations()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CHARGING_SOUNDS_AND_VIBRATION
        ):
            return charging_sounds_and_vibration()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CHARGING_STATE
        ):
            return charging_state()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CONNECTED_DEVICES
        ):
            return connected_devices()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CONTACTLESS_PAYMENTS
        ):
            return contactless_payments()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_ROAMING:
            return data_roaming()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_SAVER:
            return data_saver()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_USAGE:
            return data_usage()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_LIMIT:
            return data_limit()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_LIMIT_LEVEL
        ):
            return data_limit_level()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_WARNING:
            return data_warning()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATA_WARNING_LEVEL
        ):
            return data_warning_level()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEFAULT_ALARM_SOUND
        ):
            return default_alarm_sound()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEFAULT_NOTIFICATION_SOUND
        ):
            return default_notification_sound()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEFAULT_APPS:
            return default_apps()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEVELOPER_OPTIONS
        ):
            return developer_options()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEVICE_ASSISTANT_APP
        ):
            return device_assistant_app()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEVICE_NAME:
            return device_name()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DISPLAY_OVER_OTHER_APPS
        ):
            return display_over_other_apps()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DISPLAY_SIZE:
            return display_size()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DO_NOT_DISTURB
        ):
            return do_not_disturb()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DO_NOT_DISTURB_MESSAGES
        ):
            return do_not_disturb_messages()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DO_NOT_DISTURB_CALLS
        ):
            return do_not_disturb_calls()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DO_NOT_DISTURB_ALARMS
        ):
            return do_not_disturb_alarms()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DO_NOT_DISTURB_SCHEDULES
        ):
            return do_not_disturb_schedules()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DOUBLE_TAP_CHECK_PHONE
        ):
            return double_tap_check_phone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DRIVING_MODE:
            return driving_mode()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EARTHQUAKE_ALERTS
        ):
            return earthquake_alerts()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EMERGENCY:
            return emergency()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EMERGENCY_ALERTS
        ):
            return emergency_alerts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EMERGENCY_CONTACTS
        ):
            return emergency_contacts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EMERGENCY_INFORMATION
        ):
            return emergency_information()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ETHERNET_TETHERING
        ):
            return ethernet_tethering()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EXTRA_DIM:
            return extra_dim()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EXTREME_BATTERY_SAVER
        ):
            return extreme_battery_saver()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FACTORY_RESET:
            return factory_reset()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FIND_MY_DEVICE
        ):
            return find_my_device()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FLASHLIGHT:
            return flashlight()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FOCUS_MODE:
            return focus_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FONT_SIZE:
            return font_size()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FREE_UP_SPACE:
            return free_up_space()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FINGERPRINT_MANAGER
        ):
            return fingerprint_manager()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.GESTURES:
            return gestures()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HAPTIC_FEEDBACK_VIBRATION
        ):
            return haptic_feedback_vibration()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HARD_KEYBOARD:
            return hard_keyboard()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HEADS_UP:
            return heads_up()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HIGH_REFRESH_RATE
        ):
            return high_refresh_rate()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HOT_SPOT:
            return hot_spot()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HOTSPOT_TETHERING
        ):
            return hotspot_tethering()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HOT_WORD:
            return hot_word()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HUB_MODE:
            return hub_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.IP_ADDRESS:
            return ip_address()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.IMPROVE_LOCATION_ACCURACY
        ):
            return improve_location_accuracy()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.JUMP_TO_CAMERA
        ):
            return jump_to_camera()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.KEYBOARD_SHORTCUTS
        ):
            return keyboard_shortcuts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LIFT_CHECK_PHONE
        ):
            return lift_check_phone()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LIVE_TRANSLATE
        ):
            return live_translate()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCATION:
            return location()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCATION_HISTORY
        ):
            return location_history()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCATION_BLUETOOTH_SCANNING
        ):
            return location_bluetooth_scanning()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCATION_WIFI_SCANNING
        ):
            return location_wifi_scanning()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCK_SCREEN:
            return lock_screen()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCK_SCREEN_DEVICE_CONTROLS
        ):
            return lock_screen_device_controls()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCK_SCREEN_WALLET
        ):
            return lock_screen_wallet()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MAC_ADDRESS:
            return mac_address()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MAGNIFICATION:
            return magnification()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MAGNIFY_BUTTON
        ):
            return magnify_button()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MAGNIFY_TRIPLE_TAP
        ):
            return magnify_triple_tap()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MANIFY_BUTTON:
            return manify_button()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MANIFY_TRIPLE_TAP
        ):
            return manify_triple_tap()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MEDIA:
            return media()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MEDIA_VOLUME:
            return media_volume()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MICROPHONE_ACCESS
        ):
            return microphone_access()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MOBILE:
            return mobile()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MOBILE_DATA:
            return mobile_data()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MUSIC:
            return music()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MUTE_MODE:
            return mute_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NETWORK:
            return network()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NETWORK_RESET:
            return network_reset()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NFC:
            return nfc()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NIGHT_LIGHT_INTENSITY
        ):
            return night_light_intensity()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NIGHT_LIGHT_SWITCH
        ):
            return night_light_switch()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NIGHT_MODE:
            return night_mode()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_BADGE
        ):
            return notification_badge()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_SOUND
        ):
            return notification_sound()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_ON_SCREEN
        ):
            return notification_on_screen()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_HISTORY
        ):
            return notification_history()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFY_FOR_PUBLIC_NETWORKS
        ):
            return notify_for_public_networks()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ONEHANDED_MODE
        ):
            return onehanded_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.OS_VERSION:
            return os_version()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PASSWORD:
            return password()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PERMISSION_MANAGER
        ):
            return permission_manager()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PERMISSION_USAGE
        ):
            return permission_usage()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PERSONALIZATION
        ):
            return personalization()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PRINTING:
            return printing()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PHONE_NUMBER:
            return phone_number()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PICTURE_IN_PICTURE
        ):
            return picture_in_picture()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.POINTER_SPEED:
            return pointer_speed()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.POWER_MENU:
            return power_menu()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.REMINDERS:
            return reminders()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.REQUIRE_DEVICE_UNLOCK_FOR_NFC
        ):
            return require_device_unlock_for_nfc()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.RINGTONE:
            return ringtone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.RING_VOLUME:
            return ring_volume()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NEARBY_DEVICES_SCANNING
        ):
            return nearby_devices_scanning()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NEARBY_SHARE:
            return nearby_share()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_LOCKING_SOUND
        ):
            return screen_locking_sound()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_MAGNIFICATION
        ):
            return screen_magnification()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_TIMEOUT
        ):
            return screen_timeout()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_LOCK:
            return screen_lock()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_SAVER:
            return screen_saver()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SELECT_TO_SPEAK
        ):
            return select_to_speak()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SET_TIME_AUTOMATICALLY
        ):
            return set_time_automatically()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SET_TIME_ZONE_AUTOMATICALLY
        ):
            return set_time_zone_automatically()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SETTINGS:
            return settings()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SIM:
            return sim()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SIM_MANAGER:
            return sim_manager()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SPEECH_RATE:
            return speech_rate()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.STORAGE_USAGE:
            return storage_usage()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SWIPE_FOR_NOTIFICATION
        ):
            return swipe_for_notification()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SWITCH_ACCESS:
            return switch_access()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM_UPDATE:
            return system_update()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM_UPDATES
        ):
            return system_updates()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM_NAVIGATION
        ):
            return system_navigation()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM_NAVIGATION_GESTURES
        ):
            return system_navigation_gestures()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM_NAVIGATION_BUTTONS
        ):
            return system_navigation_buttons()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TALKBACK_PASSWORDS
        ):
            return talkback_passwords()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TEXT_TO_SPEECH
        ):
            return text_to_speech()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TIME_ZONE:
            return time_zone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.UNUSED_APPS:
            return unused_apps()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.USB:
            return usb()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.USB_TETHERING:
            return usb_tethering()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VERBOSE_TTS:
            return verbose_tts()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VIBRATE:
            return vibrate()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VIBRATION:
            return vibration()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VIBRATION_MODE
        ):
            return vibration_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VOICE:
            return voice()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VOLUME_LEVEL:
            return volume_level()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WAKE_SCREEN_FOR_NOTIFICATIONS
        ):
            return wake_screen_for_notifications()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WALLPAPERS:
            return wallpapers()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WEBVIEW:
            return webview()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WIFI:
            return wifi()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WIFI_ADD_NETWORK
        ):
            return wifi_add_network()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WIFI_ADD_NETWORK_QR_CODE
        ):
            return wifi_add_network_qr_code()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WIFI_CALLING:
            return wifi_calling()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WIFI_HOTSPOT:
            return wifi_hotspot()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_SELECT_TO_SPEAK
        ):
            return accessibility_select_to_speak()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CRISIS_ALERTS:
            return crisis_alerts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.REGULATORY_LABELS
        ):
            return regulatory_labels()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SEND_FEEDBACK:
            return send_feedback()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.OS_BUILD_NUMBER
        ):
            return os_build_number()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_SHORTCUTS
        ):
            return accessibility_shortcuts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_MENU
        ):
            return accessibility_menu()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_SOUND_AMPLIFIER
        ):
            return accessibility_sound_amplifier()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_LIVE_TRANSCRIBE
        ):
            return accessibility_live_transcribe()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_SOUND_NOTIFICATIONS
        ):
            return accessibility_sound_notifications()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_TALKBACK
        ):
            return accessibility_talkback()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_TIMEOUT
        ):
            return accessibility_timeout()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CAMERA_SETTINGS
        ):
            return camera_settings()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY_SAVER_TOGGLE
        ):
            return battery_saver_toggle()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.COVID_NOTIFICATIONS
        ):
            return covid_notifications()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_LOCATION:
            return app_location()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCATION_SERVICES
        ):
            return location_services()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PRIVATE_DNS:
            return private_dns()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.UNRESTRICTED_DATA
        ):
            return unrestricted_data()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PREFERRED_NETWORK
        ):
            return preferred_network()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NETWORK_PREFERENCES
        ):
            return network_preferences()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PASSWORDS_AND_ACCOUNTS
        ):
            return passwords_and_accounts()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PRIVACY_DASHBOARD
        ):
            return privacy_dashboard()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MORE_SECURITY:
            return more_security()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_PINNING:
            return app_pinning()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CONFIRM_SIM_DELETION
        ):
            return confirm_sim_deletion()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ENCRYPT_PHONE:
            return encrypt_phone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FACE_UNLOCK:
            return face_unlock()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.INSTALL_UNKNOWN_APPS
        ):
            return install_unknown_apps()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOW_PLAYING:
            return now_playing()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.STAY_AWAKE:
            return stay_awake()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_VOICE
        ):
            return assistant_voice()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.RESET_BLUETOOTH_WIFI
        ):
            return reset_bluetooth_wifi()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEFAULT_PHONE_APP
        ):
            return default_phone_app()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.GOOGLE_ACCOUNT
        ):
            return google_account()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_CAPTION_SIZE_AND_STYLE
        ):
            return accessibility_caption_size_and_style()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_CAPTION_STYLE
        ):
            return accessibility_caption_style()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_CAPTION_TEXT
        ):
            return accessibility_caption_text()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_CAPTION_PREFERENCES
        ):
            return accessibility_caption_preferences()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_COLOR_AND_MOTION
        ):
            return accessibility_color_and_motion()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_BOLD_TEXT
        ):
            return accessibility_bold_text()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LIVE_CAPTION:
            return live_caption()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.POWER_BUTTON_ENDS_CALL
        ):
            return power_button_ends_call()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TOUCH_AND_HOLD_DELAY
        ):
            return touch_and_hold_delay()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCESSIBILITY_VOICE_ACCESS
        ):
            return accessibility_voice_access()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SMS_PERMISSIONS
        ):
            return sms_permissions()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SPECIAL_APP_ACCESS
        ):
            return special_app_access()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DARK_THEME_SCHEDULE
        ):
            return dark_theme_schedule()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LOCK_SCREEN_TEXT
        ):
            return lock_screen_text()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NIGHT_LIGHT_SCHEDULE
        ):
            return night_light_schedule()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AUTOFILL:
            return autofill()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.USAGE_AND_DIAGNOSTICS
        ):
            return usage_and_diagnostics()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SENSITIVE_NOTIFICATIONS
        ):
            return sensitive_notifications()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ENCRYPTION_AND_CREDENTIALS
        ):
            return encryption_and_credentials()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SPACIAL_AUDIO:
            return spacial_audio()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.RESET_OPTIONS:
            return reset_options()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.QUICK_TAP:
            return quick_tap()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TIPS_AND_SUPPORT
        ):
            return tips_and_support()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SCREEN_ATTENTION
        ):
            return screen_attention()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BLUETOOTH_TETHERING
        ):
            return bluetooth_tethering()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ALL_APPS:
            return all_apps()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.EXTEND_UNLOCK:
            return extend_unlock()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CLEAR_CALLING:
            return clear_calling()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.GOOGLE_SETTINGS
        ):
            return google_settings()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APP_LANGUAGES:
            return app_languages()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SIM_STATUS:
            return sim_status()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MICROPHONE_PERMISSIONS
        ):
            return microphone_permissions()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.GOOGLE_PLAY_UPDATE
        ):
            return google_play_update()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ADD_GOOGLE_ACCOUNT
        ):
            return add_google_account()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT_SPOKEN_NOTIFICATIONS
        ):
            return assistant_spoken_notifications()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ABOUT_PHONE:
            return about_phone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ACCOUNTS:
            return accounts()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.APPLICATION:
            return application()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ASSISTANT:
            return assistant()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AUDIO:
            return audio()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BATTERY:
            return battery()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BELL_SCHEDULE:
            return bell_schedule()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CONTINUED_CONVERSATION
        ):
            return continued_conversation()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DATE_TIME:
            return date_time()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DARK_THEME:
            return dark_theme()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DEVICE_INFO:
            return device_info()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DICTIONARY:
            return dictionary()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DIGITAL_WELLBEING
        ):
            return digital_wellbeing()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DISPLAY:
            return display()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LANGUAGE:
            return language()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NIGHT_LIGHT:
            return night_light()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION:
            return notification()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_VOLUME
        ):
            return notification_volume()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PHONE_RINGTONE
        ):
            return phone_ringtone()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PRIVACY:
            return privacy()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ROAMING:
            return roaming()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.ROUTINES:
            return routines()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SEARCH:
            return search()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SECURITY:
            return security()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SOUND:
            return sound()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SPELL_CHECKER:
            return spell_checker()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.SYSTEM:
            return system()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.STORAGE:
            return storage()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VPN:
            return vpn()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.AUTOCLICK:
            return autoclick()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CARET_HIGHLIGHT
        ):
            return caret_highlight()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CHROMEVOX:
            return chromevox()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.CURSOR_HIGHLIGHT
        ):
            return cursor_highlight()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.DOCKED_MAGNIFIER
        ):
            return docked_magnifier()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FOCUS_HIGHLIGHT
        ):
            return focus_highlight()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.FULLSCREEN_MAGNIFIER
        ):
            return fullscreen_magnifier()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.HIGH_CONTRAST_MODE
        ):
            return high_contrast_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.LARGE_CURSOR:
            return large_cursor()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.MONO_AUDIO:
            return mono_audio()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.STICKY_KEYS:
            return sticky_keys()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TAP_DRAGGING:
            return tap_dragging()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.VIRTUAL_KEYBOARD
        ):
            return virtual_keyboard()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WEARABLE_AMBIENT
        ):
            return wearable_ambient()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WEARABLE_NOISE_CANCELLATION
        ):
            return wearable_noise_cancellation()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WEARABLE_TOUCH_CONTROLS
        ):
            return wearable_touch_controls()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.RAISE_TO_TALK:
            return raise_to_talk()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.BEDTIME_MODE:
            return bedtime_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.THEATER_MODE:
            return theater_mode()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.TOUCH_LOCK:
            return touch_lock()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.PRESS_AND_HOLD
        ):
            return press_and_hold()
        if self is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.WATCH_FACE:
            return watch_face()
        if (
            self
            is AssistantApiClientOpPropertiesDeviceModifySettingClientOpPropertySupportedSettingsItem.NOTIFICATION_ANNOUNCEMENT
        ):
            return notification_announcement()
