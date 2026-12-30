

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingUrlPatternUrlTreeUrlFeatureType(enum.StrEnum):
    HOST_SEGMENT = "HOST_SEGMENT"
    PATH_SEGMENT = "PATH_SEGMENT"
    DOCUMENT_NAME_SEGMENT = "DOCUMENT_NAME_SEGMENT"
    QUERY_NAME = "QUERY_NAME"
    QUERY_VALUE = "QUERY_VALUE"
    HOST_SEGMENT_COUNT = "HOST_SEGMENT_COUNT"
    PATH_SEGMENT_COUNT = "PATH_SEGMENT_COUNT"
    QUERY_COUNT = "QUERY_COUNT"
    GMAIL_SUBJECT = "GMAIL_SUBJECT"
    GMAIL_BODY_TEXT = "GMAIL_BODY_TEXT"
    GMAIL_BODY_TREE = "GMAIL_BODY_TREE"
    PROTOCOL = "PROTOCOL"
    PACKAGE_ID = "PACKAGE_ID"
    SCHEME = "SCHEME"
    AUTHORITY = "AUTHORITY"
    APP_URI_PATH_SEGMENT = "APP_URI_PATH_SEGMENT"
    APP_URI_PATH_SEGMENT_COUNT = "APP_URI_PATH_SEGMENT_COUNT"
    APP_URI_DOCUMENT_NAME_SEGMENT = "APP_URI_DOCUMENT_NAME_SEGMENT"
    APP_URI_QUERY_NAME = "APP_URI_QUERY_NAME"
    APP_URI_QUERY_VALUE = "APP_URI_QUERY_VALUE"

    def visit(
        self,
        host_segment: typing.Callable[[], T_Result],
        path_segment: typing.Callable[[], T_Result],
        document_name_segment: typing.Callable[[], T_Result],
        query_name: typing.Callable[[], T_Result],
        query_value: typing.Callable[[], T_Result],
        host_segment_count: typing.Callable[[], T_Result],
        path_segment_count: typing.Callable[[], T_Result],
        query_count: typing.Callable[[], T_Result],
        gmail_subject: typing.Callable[[], T_Result],
        gmail_body_text: typing.Callable[[], T_Result],
        gmail_body_tree: typing.Callable[[], T_Result],
        protocol: typing.Callable[[], T_Result],
        package_id: typing.Callable[[], T_Result],
        scheme: typing.Callable[[], T_Result],
        authority: typing.Callable[[], T_Result],
        app_uri_path_segment: typing.Callable[[], T_Result],
        app_uri_path_segment_count: typing.Callable[[], T_Result],
        app_uri_document_name_segment: typing.Callable[[], T_Result],
        app_uri_query_name: typing.Callable[[], T_Result],
        app_uri_query_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.HOST_SEGMENT:
            return host_segment()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.PATH_SEGMENT:
            return path_segment()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.DOCUMENT_NAME_SEGMENT:
            return document_name_segment()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.QUERY_NAME:
            return query_name()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.QUERY_VALUE:
            return query_value()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.HOST_SEGMENT_COUNT:
            return host_segment_count()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.PATH_SEGMENT_COUNT:
            return path_segment_count()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.QUERY_COUNT:
            return query_count()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.GMAIL_SUBJECT:
            return gmail_subject()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.GMAIL_BODY_TEXT:
            return gmail_body_text()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.GMAIL_BODY_TREE:
            return gmail_body_tree()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.PROTOCOL:
            return protocol()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.PACKAGE_ID:
            return package_id()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.SCHEME:
            return scheme()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.AUTHORITY:
            return authority()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.APP_URI_PATH_SEGMENT:
            return app_uri_path_segment()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.APP_URI_PATH_SEGMENT_COUNT:
            return app_uri_path_segment_count()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.APP_URI_DOCUMENT_NAME_SEGMENT:
            return app_uri_document_name_segment()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.APP_URI_QUERY_NAME:
            return app_uri_query_name()
        if self is IndexingUrlPatternUrlTreeUrlFeatureType.APP_URI_QUERY_VALUE:
            return app_uri_query_value()
