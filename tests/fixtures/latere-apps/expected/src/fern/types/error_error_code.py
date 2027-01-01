

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorErrorCode(enum.StrEnum):
    """
    The row of `x-insula-errors` this refusal is. Branch on it; the sentence may change.
    """

    ACCESS_PASS_INVALID = "access_pass_invalid"
    APP_DELETING = "app_deleting"
    APP_NOT_FOUND = "app_not_found"
    AUDIENCE_MISMATCH = "audience_mismatch"
    AUTHORIZER_UNAVAILABLE = "authorizer_unavailable"
    FORBIDDEN = "forbidden"
    FRAME_UNAVAILABLE = "frame_unavailable"
    GALLERY_CLOSED = "gallery_closed"
    ID_TOO_SHORT = "id_too_short"
    INTERNAL_ERROR = "internal_error"
    INVALID_REQUEST = "invalid_request"
    INVALID_SLUG = "invalid_slug"
    LISTING_APP_UNAVAILABLE = "listing_app_unavailable"
    LISTING_INVALID = "listing_invalid"
    LISTING_NEEDS_PUBLIC = "listing_needs_public"
    LISTING_NOT_FOUND = "listing_not_found"
    LISTING_STATE_CONFLICT = "listing_state_conflict"
    NOT_FOUND = "not_found"
    PAUSED_BY_PLATFORM = "paused_by_platform"
    RATE_LIMITED = "rate_limited"
    REF_NOT_FOUND = "ref_not_found"
    RELEASE_NOT_FOUND = "release_not_found"
    REPORT_NOT_FOUND = "report_not_found"
    REPORT_RATE_EXCEEDED = "report_rate_exceeded"
    REPOSITORY_CREATE_FAILED = "repository_create_failed"
    REPOSITORY_NAME_TAKEN = "repository_name_taken"
    REPOSITORY_UNAVAILABLE = "repository_unavailable"
    SETTING_INVALID = "setting_invalid"
    SETTING_UNSUPPORTED = "setting_unsupported"
    SLUG_GENERATION_FAILED = "slug_generation_failed"
    SLUG_HELD = "slug_held"
    SLUG_RESERVED = "slug_reserved"
    SLUG_TAKEN = "slug_taken"
    THUMBNAIL_NOT_FOUND = "thumbnail_not_found"
    TOKEN_EXPIRED = "token_expired"
    UNAUTHENTICATED = "unauthenticated"

    def visit(
        self,
        access_pass_invalid: typing.Callable[[], T_Result],
        app_deleting: typing.Callable[[], T_Result],
        app_not_found: typing.Callable[[], T_Result],
        audience_mismatch: typing.Callable[[], T_Result],
        authorizer_unavailable: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        frame_unavailable: typing.Callable[[], T_Result],
        gallery_closed: typing.Callable[[], T_Result],
        id_too_short: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        invalid_request: typing.Callable[[], T_Result],
        invalid_slug: typing.Callable[[], T_Result],
        listing_app_unavailable: typing.Callable[[], T_Result],
        listing_invalid: typing.Callable[[], T_Result],
        listing_needs_public: typing.Callable[[], T_Result],
        listing_not_found: typing.Callable[[], T_Result],
        listing_state_conflict: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        paused_by_platform: typing.Callable[[], T_Result],
        rate_limited: typing.Callable[[], T_Result],
        ref_not_found: typing.Callable[[], T_Result],
        release_not_found: typing.Callable[[], T_Result],
        report_not_found: typing.Callable[[], T_Result],
        report_rate_exceeded: typing.Callable[[], T_Result],
        repository_create_failed: typing.Callable[[], T_Result],
        repository_name_taken: typing.Callable[[], T_Result],
        repository_unavailable: typing.Callable[[], T_Result],
        setting_invalid: typing.Callable[[], T_Result],
        setting_unsupported: typing.Callable[[], T_Result],
        slug_generation_failed: typing.Callable[[], T_Result],
        slug_held: typing.Callable[[], T_Result],
        slug_reserved: typing.Callable[[], T_Result],
        slug_taken: typing.Callable[[], T_Result],
        thumbnail_not_found: typing.Callable[[], T_Result],
        token_expired: typing.Callable[[], T_Result],
        unauthenticated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorErrorCode.ACCESS_PASS_INVALID:
            return access_pass_invalid()
        if self is ErrorErrorCode.APP_DELETING:
            return app_deleting()
        if self is ErrorErrorCode.APP_NOT_FOUND:
            return app_not_found()
        if self is ErrorErrorCode.AUDIENCE_MISMATCH:
            return audience_mismatch()
        if self is ErrorErrorCode.AUTHORIZER_UNAVAILABLE:
            return authorizer_unavailable()
        if self is ErrorErrorCode.FORBIDDEN:
            return forbidden()
        if self is ErrorErrorCode.FRAME_UNAVAILABLE:
            return frame_unavailable()
        if self is ErrorErrorCode.GALLERY_CLOSED:
            return gallery_closed()
        if self is ErrorErrorCode.ID_TOO_SHORT:
            return id_too_short()
        if self is ErrorErrorCode.INTERNAL_ERROR:
            return internal_error()
        if self is ErrorErrorCode.INVALID_REQUEST:
            return invalid_request()
        if self is ErrorErrorCode.INVALID_SLUG:
            return invalid_slug()
        if self is ErrorErrorCode.LISTING_APP_UNAVAILABLE:
            return listing_app_unavailable()
        if self is ErrorErrorCode.LISTING_INVALID:
            return listing_invalid()
        if self is ErrorErrorCode.LISTING_NEEDS_PUBLIC:
            return listing_needs_public()
        if self is ErrorErrorCode.LISTING_NOT_FOUND:
            return listing_not_found()
        if self is ErrorErrorCode.LISTING_STATE_CONFLICT:
            return listing_state_conflict()
        if self is ErrorErrorCode.NOT_FOUND:
            return not_found()
        if self is ErrorErrorCode.PAUSED_BY_PLATFORM:
            return paused_by_platform()
        if self is ErrorErrorCode.RATE_LIMITED:
            return rate_limited()
        if self is ErrorErrorCode.REF_NOT_FOUND:
            return ref_not_found()
        if self is ErrorErrorCode.RELEASE_NOT_FOUND:
            return release_not_found()
        if self is ErrorErrorCode.REPORT_NOT_FOUND:
            return report_not_found()
        if self is ErrorErrorCode.REPORT_RATE_EXCEEDED:
            return report_rate_exceeded()
        if self is ErrorErrorCode.REPOSITORY_CREATE_FAILED:
            return repository_create_failed()
        if self is ErrorErrorCode.REPOSITORY_NAME_TAKEN:
            return repository_name_taken()
        if self is ErrorErrorCode.REPOSITORY_UNAVAILABLE:
            return repository_unavailable()
        if self is ErrorErrorCode.SETTING_INVALID:
            return setting_invalid()
        if self is ErrorErrorCode.SETTING_UNSUPPORTED:
            return setting_unsupported()
        if self is ErrorErrorCode.SLUG_GENERATION_FAILED:
            return slug_generation_failed()
        if self is ErrorErrorCode.SLUG_HELD:
            return slug_held()
        if self is ErrorErrorCode.SLUG_RESERVED:
            return slug_reserved()
        if self is ErrorErrorCode.SLUG_TAKEN:
            return slug_taken()
        if self is ErrorErrorCode.THUMBNAIL_NOT_FOUND:
            return thumbnail_not_found()
        if self is ErrorErrorCode.TOKEN_EXPIRED:
            return token_expired()
        if self is ErrorErrorCode.UNAUTHENTICATED:
            return unauthenticated()
