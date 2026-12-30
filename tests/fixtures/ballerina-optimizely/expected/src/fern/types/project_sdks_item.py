

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectSdksItem(enum.StrEnum):
    ANDROID = "android"
    ANDROID_TV = "android_tv"
    IOS = "ios"
    JAVA = "java"
    JAVASCRIPT = "javascript"
    NODE = "node"
    PHP = "php"
    PYTHON = "python"
    RUBY = "ruby"
    TV_OS = "tv_os"

    def visit(
        self,
        android: typing.Callable[[], T_Result],
        android_tv: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        java: typing.Callable[[], T_Result],
        javascript: typing.Callable[[], T_Result],
        node: typing.Callable[[], T_Result],
        php: typing.Callable[[], T_Result],
        python: typing.Callable[[], T_Result],
        ruby: typing.Callable[[], T_Result],
        tv_os: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProjectSdksItem.ANDROID:
            return android()
        if self is ProjectSdksItem.ANDROID_TV:
            return android_tv()
        if self is ProjectSdksItem.IOS:
            return ios()
        if self is ProjectSdksItem.JAVA:
            return java()
        if self is ProjectSdksItem.JAVASCRIPT:
            return javascript()
        if self is ProjectSdksItem.NODE:
            return node()
        if self is ProjectSdksItem.PHP:
            return php()
        if self is ProjectSdksItem.PYTHON:
            return python()
        if self is ProjectSdksItem.RUBY:
            return ruby()
        if self is ProjectSdksItem.TV_OS:
            return tv_os()
