



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account_blocked_error import AccountBlockedError
    from .account_limits_exceeded_error import AccountLimitsExceededError
    from .account_unpaid_error import AccountUnpaidError
    from .auto_store_disabled_error import AutoStoreDisabledError
    from .bad_request_error_body import BadRequestErrorBody
    from .content_info import ContentInfo
    from .content_info_mime import ContentInfoMime
    from .expire_type import ExpireType
    from .file_id_invalid_error import FileIdInvalidError
    from .file_id_required_error import FileIdRequiredError
    from .file_infected_error import FileInfectedError
    from .file_metadata_key_duplicated_error import FileMetadataKeyDuplicatedError
    from .file_metadata_key_empty_error import FileMetadataKeyEmptyError
    from .file_metadata_key_forbidden_error import FileMetadataKeyForbiddenError
    from .file_metadata_key_length_too_big_error import FileMetadataKeyLengthTooBigError
    from .file_metadata_keys_number_too_big_error import FileMetadataKeysNumberTooBigError
    from .file_metadata_value_empty_error import FileMetadataValueEmptyError
    from .file_metadata_value_forbidden_error import FileMetadataValueForbiddenError
    from .file_metadata_value_length_too_big_error import FileMetadataValueLengthTooBigError
    from .file_not_found_error import FileNotFoundError
    from .file_size_limit_exceeded_error import FileSizeLimitExceededError
    from .file_type_forbidden_error import FileTypeForbiddenError
    from .file_upload_info import FileUploadInfo
    from .file_upload_info_error_status import FileUploadInfoErrorStatus
    from .file_upload_info_error_status_status import FileUploadInfoErrorStatusStatus
    from .file_upload_info_from_url import FileUploadInfoFromUrl
    from .file_upload_info_from_url_type import FileUploadInfoFromUrlType
    from .file_upload_info_progress_status import FileUploadInfoProgressStatus
    from .file_upload_info_progress_status_status import FileUploadInfoProgressStatusStatus
    from .file_upload_info_success_status import FileUploadInfoSuccessStatus
    from .file_upload_info_success_status_status import FileUploadInfoSuccessStatusStatus
    from .file_upload_info_unknown_status import FileUploadInfoUnknownStatus
    from .file_upload_info_unknown_status_status import FileUploadInfoUnknownStatusStatus
    from .file_upload_info_waiting_status import FileUploadInfoWaitingStatus
    from .file_upload_info_waiting_status_status import FileUploadInfoWaitingStatusStatus
    from .files_required_error import FilesRequiredError
    from .forbidden_error_body import ForbiddenErrorBody
    from .from_url_upload_response_schema import FromUrlUploadResponseSchema
    from .from_url_upload_response_schema_type import FromUrlUploadResponseSchemaType
    from .group_file_url_parsing_failed_error import GroupFileUrlParsingFailedError
    from .group_files_invalid_error import GroupFilesInvalidError
    from .group_files_not_found_error import GroupFilesNotFoundError
    from .group_id_required_error import GroupIdRequiredError
    from .group_info import GroupInfo
    from .group_not_found_error import GroupNotFoundError
    from .hostname_not_found_error import HostnameNotFoundError
    from .image_info import ImageInfo
    from .image_info_color_mode import ImageInfoColorMode
    from .image_info_geo_location import ImageInfoGeoLocation
    from .legacy_video_info import LegacyVideoInfo
    from .legacy_video_info_audio import LegacyVideoInfoAudio
    from .legacy_video_info_video import LegacyVideoInfoVideo
    from .metadata import Metadata
    from .metadata_value import MetadataValue
    from .multipart_file_already_uploaded_error import MultipartFileAlreadyUploadedError
    from .multipart_file_completion_failed_error import MultipartFileCompletionFailedError
    from .multipart_file_id_required_error import MultipartFileIdRequiredError
    from .multipart_file_size_limit_exceeded_error import MultipartFileSizeLimitExceededError
    from .multipart_file_size_too_small_error import MultipartFileSizeTooSmallError
    from .multipart_part_size_invalid_error import MultipartPartSizeInvalidError
    from .multipart_part_size_too_big_error import MultipartPartSizeTooBigError
    from .multipart_part_size_too_small_error import MultipartPartSizeTooSmallError
    from .multipart_size_invalid_error import MultipartSizeInvalidError
    from .multipart_upload_size_too_large_error import MultipartUploadSizeTooLargeError
    from .multipart_upload_size_too_small_error import MultipartUploadSizeTooSmallError
    from .null_characters_forbidden_error import NullCharactersForbiddenError
    from .post_request_parser_failed_error import PostRequestParserFailedError
    from .project_public_key_removed_error import ProjectPublicKeyRemovedError
    from .project_public_key_type import ProjectPublicKeyType
    from .public_key_invalid_error import PublicKeyInvalidError
    from .public_key_required_error import PublicKeyRequiredError
    from .request_fileds_number_limit_exceeded_error import RequestFiledsNumberLimitExceededError
    from .request_param_required_error import RequestParamRequiredError
    from .schemas_image_info import SchemasImageInfo
    from .schemas_image_info_color_mode import SchemasImageInfoColorMode
    from .schemas_image_info_geo_location import SchemasImageInfoGeoLocation
    from .signature_expiration_error import SignatureExpirationError
    from .signature_expiration_invalid_error import SignatureExpirationInvalidError
    from .signature_expiration_required_error import SignatureExpirationRequiredError
    from .signature_invalid_error import SignatureInvalidError
    from .signature_required_error import SignatureRequiredError
    from .signature_type import SignatureType
    from .source_url_required_error import SourceUrlRequiredError
    from .store_type import StoreType
    from .token_required_error import TokenRequiredError
    from .upload_failed_error import UploadFailedError
    from .uploadcare_public_key_invalid_error import UploadcarePublicKeyInvalidError
    from .uploadcare_public_key_required_error import UploadcarePublicKeyRequiredError
    from .url_blacklisted_error import UrlBlacklistedError
    from .url_host_malformed_error import UrlHostMalformedError
    from .url_host_private_ip_forbidden_error import UrlHostPrivateIpForbiddenError
    from .url_host_required_error import UrlHostRequiredError
    from .url_parsing_failed_error import UrlParsingFailedError
    from .url_scheme_invalid_error import UrlSchemeInvalidError
    from .url_scheme_required_error import UrlSchemeRequiredError
    from .uuid_invalid_error import UuidInvalidError
    from .video_info import VideoInfo
    from .video_info_audio_item import VideoInfoAudioItem
    from .video_info_video_item import VideoInfoVideoItem
_dynamic_imports: typing.Dict[str, str] = {
    "AccountBlockedError": ".account_blocked_error",
    "AccountLimitsExceededError": ".account_limits_exceeded_error",
    "AccountUnpaidError": ".account_unpaid_error",
    "AutoStoreDisabledError": ".auto_store_disabled_error",
    "BadRequestErrorBody": ".bad_request_error_body",
    "ContentInfo": ".content_info",
    "ContentInfoMime": ".content_info_mime",
    "ExpireType": ".expire_type",
    "FileIdInvalidError": ".file_id_invalid_error",
    "FileIdRequiredError": ".file_id_required_error",
    "FileInfectedError": ".file_infected_error",
    "FileMetadataKeyDuplicatedError": ".file_metadata_key_duplicated_error",
    "FileMetadataKeyEmptyError": ".file_metadata_key_empty_error",
    "FileMetadataKeyForbiddenError": ".file_metadata_key_forbidden_error",
    "FileMetadataKeyLengthTooBigError": ".file_metadata_key_length_too_big_error",
    "FileMetadataKeysNumberTooBigError": ".file_metadata_keys_number_too_big_error",
    "FileMetadataValueEmptyError": ".file_metadata_value_empty_error",
    "FileMetadataValueForbiddenError": ".file_metadata_value_forbidden_error",
    "FileMetadataValueLengthTooBigError": ".file_metadata_value_length_too_big_error",
    "FileNotFoundError": ".file_not_found_error",
    "FileSizeLimitExceededError": ".file_size_limit_exceeded_error",
    "FileTypeForbiddenError": ".file_type_forbidden_error",
    "FileUploadInfo": ".file_upload_info",
    "FileUploadInfoErrorStatus": ".file_upload_info_error_status",
    "FileUploadInfoErrorStatusStatus": ".file_upload_info_error_status_status",
    "FileUploadInfoFromUrl": ".file_upload_info_from_url",
    "FileUploadInfoFromUrlType": ".file_upload_info_from_url_type",
    "FileUploadInfoProgressStatus": ".file_upload_info_progress_status",
    "FileUploadInfoProgressStatusStatus": ".file_upload_info_progress_status_status",
    "FileUploadInfoSuccessStatus": ".file_upload_info_success_status",
    "FileUploadInfoSuccessStatusStatus": ".file_upload_info_success_status_status",
    "FileUploadInfoUnknownStatus": ".file_upload_info_unknown_status",
    "FileUploadInfoUnknownStatusStatus": ".file_upload_info_unknown_status_status",
    "FileUploadInfoWaitingStatus": ".file_upload_info_waiting_status",
    "FileUploadInfoWaitingStatusStatus": ".file_upload_info_waiting_status_status",
    "FilesRequiredError": ".files_required_error",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "FromUrlUploadResponseSchema": ".from_url_upload_response_schema",
    "FromUrlUploadResponseSchemaType": ".from_url_upload_response_schema_type",
    "GroupFileUrlParsingFailedError": ".group_file_url_parsing_failed_error",
    "GroupFilesInvalidError": ".group_files_invalid_error",
    "GroupFilesNotFoundError": ".group_files_not_found_error",
    "GroupIdRequiredError": ".group_id_required_error",
    "GroupInfo": ".group_info",
    "GroupNotFoundError": ".group_not_found_error",
    "HostnameNotFoundError": ".hostname_not_found_error",
    "ImageInfo": ".image_info",
    "ImageInfoColorMode": ".image_info_color_mode",
    "ImageInfoGeoLocation": ".image_info_geo_location",
    "LegacyVideoInfo": ".legacy_video_info",
    "LegacyVideoInfoAudio": ".legacy_video_info_audio",
    "LegacyVideoInfoVideo": ".legacy_video_info_video",
    "Metadata": ".metadata",
    "MetadataValue": ".metadata_value",
    "MultipartFileAlreadyUploadedError": ".multipart_file_already_uploaded_error",
    "MultipartFileCompletionFailedError": ".multipart_file_completion_failed_error",
    "MultipartFileIdRequiredError": ".multipart_file_id_required_error",
    "MultipartFileSizeLimitExceededError": ".multipart_file_size_limit_exceeded_error",
    "MultipartFileSizeTooSmallError": ".multipart_file_size_too_small_error",
    "MultipartPartSizeInvalidError": ".multipart_part_size_invalid_error",
    "MultipartPartSizeTooBigError": ".multipart_part_size_too_big_error",
    "MultipartPartSizeTooSmallError": ".multipart_part_size_too_small_error",
    "MultipartSizeInvalidError": ".multipart_size_invalid_error",
    "MultipartUploadSizeTooLargeError": ".multipart_upload_size_too_large_error",
    "MultipartUploadSizeTooSmallError": ".multipart_upload_size_too_small_error",
    "NullCharactersForbiddenError": ".null_characters_forbidden_error",
    "PostRequestParserFailedError": ".post_request_parser_failed_error",
    "ProjectPublicKeyRemovedError": ".project_public_key_removed_error",
    "ProjectPublicKeyType": ".project_public_key_type",
    "PublicKeyInvalidError": ".public_key_invalid_error",
    "PublicKeyRequiredError": ".public_key_required_error",
    "RequestFiledsNumberLimitExceededError": ".request_fileds_number_limit_exceeded_error",
    "RequestParamRequiredError": ".request_param_required_error",
    "SchemasImageInfo": ".schemas_image_info",
    "SchemasImageInfoColorMode": ".schemas_image_info_color_mode",
    "SchemasImageInfoGeoLocation": ".schemas_image_info_geo_location",
    "SignatureExpirationError": ".signature_expiration_error",
    "SignatureExpirationInvalidError": ".signature_expiration_invalid_error",
    "SignatureExpirationRequiredError": ".signature_expiration_required_error",
    "SignatureInvalidError": ".signature_invalid_error",
    "SignatureRequiredError": ".signature_required_error",
    "SignatureType": ".signature_type",
    "SourceUrlRequiredError": ".source_url_required_error",
    "StoreType": ".store_type",
    "TokenRequiredError": ".token_required_error",
    "UploadFailedError": ".upload_failed_error",
    "UploadcarePublicKeyInvalidError": ".uploadcare_public_key_invalid_error",
    "UploadcarePublicKeyRequiredError": ".uploadcare_public_key_required_error",
    "UrlBlacklistedError": ".url_blacklisted_error",
    "UrlHostMalformedError": ".url_host_malformed_error",
    "UrlHostPrivateIpForbiddenError": ".url_host_private_ip_forbidden_error",
    "UrlHostRequiredError": ".url_host_required_error",
    "UrlParsingFailedError": ".url_parsing_failed_error",
    "UrlSchemeInvalidError": ".url_scheme_invalid_error",
    "UrlSchemeRequiredError": ".url_scheme_required_error",
    "UuidInvalidError": ".uuid_invalid_error",
    "VideoInfo": ".video_info",
    "VideoInfoAudioItem": ".video_info_audio_item",
    "VideoInfoVideoItem": ".video_info_video_item",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AccountBlockedError",
    "AccountLimitsExceededError",
    "AccountUnpaidError",
    "AutoStoreDisabledError",
    "BadRequestErrorBody",
    "ContentInfo",
    "ContentInfoMime",
    "ExpireType",
    "FileIdInvalidError",
    "FileIdRequiredError",
    "FileInfectedError",
    "FileMetadataKeyDuplicatedError",
    "FileMetadataKeyEmptyError",
    "FileMetadataKeyForbiddenError",
    "FileMetadataKeyLengthTooBigError",
    "FileMetadataKeysNumberTooBigError",
    "FileMetadataValueEmptyError",
    "FileMetadataValueForbiddenError",
    "FileMetadataValueLengthTooBigError",
    "FileNotFoundError",
    "FileSizeLimitExceededError",
    "FileTypeForbiddenError",
    "FileUploadInfo",
    "FileUploadInfoErrorStatus",
    "FileUploadInfoErrorStatusStatus",
    "FileUploadInfoFromUrl",
    "FileUploadInfoFromUrlType",
    "FileUploadInfoProgressStatus",
    "FileUploadInfoProgressStatusStatus",
    "FileUploadInfoSuccessStatus",
    "FileUploadInfoSuccessStatusStatus",
    "FileUploadInfoUnknownStatus",
    "FileUploadInfoUnknownStatusStatus",
    "FileUploadInfoWaitingStatus",
    "FileUploadInfoWaitingStatusStatus",
    "FilesRequiredError",
    "ForbiddenErrorBody",
    "FromUrlUploadResponseSchema",
    "FromUrlUploadResponseSchemaType",
    "GroupFileUrlParsingFailedError",
    "GroupFilesInvalidError",
    "GroupFilesNotFoundError",
    "GroupIdRequiredError",
    "GroupInfo",
    "GroupNotFoundError",
    "HostnameNotFoundError",
    "ImageInfo",
    "ImageInfoColorMode",
    "ImageInfoGeoLocation",
    "LegacyVideoInfo",
    "LegacyVideoInfoAudio",
    "LegacyVideoInfoVideo",
    "Metadata",
    "MetadataValue",
    "MultipartFileAlreadyUploadedError",
    "MultipartFileCompletionFailedError",
    "MultipartFileIdRequiredError",
    "MultipartFileSizeLimitExceededError",
    "MultipartFileSizeTooSmallError",
    "MultipartPartSizeInvalidError",
    "MultipartPartSizeTooBigError",
    "MultipartPartSizeTooSmallError",
    "MultipartSizeInvalidError",
    "MultipartUploadSizeTooLargeError",
    "MultipartUploadSizeTooSmallError",
    "NullCharactersForbiddenError",
    "PostRequestParserFailedError",
    "ProjectPublicKeyRemovedError",
    "ProjectPublicKeyType",
    "PublicKeyInvalidError",
    "PublicKeyRequiredError",
    "RequestFiledsNumberLimitExceededError",
    "RequestParamRequiredError",
    "SchemasImageInfo",
    "SchemasImageInfoColorMode",
    "SchemasImageInfoGeoLocation",
    "SignatureExpirationError",
    "SignatureExpirationInvalidError",
    "SignatureExpirationRequiredError",
    "SignatureInvalidError",
    "SignatureRequiredError",
    "SignatureType",
    "SourceUrlRequiredError",
    "StoreType",
    "TokenRequiredError",
    "UploadFailedError",
    "UploadcarePublicKeyInvalidError",
    "UploadcarePublicKeyRequiredError",
    "UrlBlacklistedError",
    "UrlHostMalformedError",
    "UrlHostPrivateIpForbiddenError",
    "UrlHostRequiredError",
    "UrlParsingFailedError",
    "UrlSchemeInvalidError",
    "UrlSchemeRequiredError",
    "UuidInvalidError",
    "VideoInfo",
    "VideoInfoAudioItem",
    "VideoInfoVideoItem",
]
