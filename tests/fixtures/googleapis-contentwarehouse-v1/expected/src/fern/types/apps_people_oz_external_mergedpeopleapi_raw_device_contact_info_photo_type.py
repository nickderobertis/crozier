

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType(enum.StrEnum):
    """
    The type of photo from the device (if any).
    """

    PHOTO_TYPE_UNKNOWN = "PHOTO_TYPE_UNKNOWN"
    NO_PHOTO = "NO_PHOTO"
    THUMBNAIL = "THUMBNAIL"
    FULL_SIZE_PHOTO = "FULL_SIZE_PHOTO"

    def visit(
        self,
        photo_type_unknown: typing.Callable[[], T_Result],
        no_photo: typing.Callable[[], T_Result],
        thumbnail: typing.Callable[[], T_Result],
        full_size_photo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType.PHOTO_TYPE_UNKNOWN:
            return photo_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType.NO_PHOTO:
            return no_photo()
        if self is AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType.THUMBNAIL:
            return thumbnail()
        if self is AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfoPhotoType.FULL_SIZE_PHOTO:
            return full_size_photo()
