

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthoringCapability(enum.StrEnum):
    """
    The coarse kind of work a preset delivers.

    A two-member split rather than a spectrum: a consumer branches on whether a
    preset produces vault documents or source changes, and nothing served today
    distinguishes finer than that.

    Naming what this does NOT decide, because the field's name invites the
    assumption: this is a DESCRIPTION of a preset, not a gate on one. Nothing in
    the run-admission path reads it - the submitter gate reaches the same
    underlying question through its own derivation - so a wrong value here
    misinforms a reader and refuses nobody.
    """

    CODING = "coding"
    DOCUMENT_AUTHORING = "document_authoring"

    def visit(
        self, coding: typing.Callable[[], T_Result], document_authoring: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AuthoringCapability.CODING:
            return coding()
        if self is AuthoringCapability.DOCUMENT_AUTHORING:
            return document_authoring()
