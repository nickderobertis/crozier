

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PresetOrigin(enum.StrEnum):
    """
    Which source supplied a discovered preset.

    ``WORKSPACE`` outranks ``BUNDLED`` for the same id, because a workspace
    definition shadows the shipped one; the origin therefore reports where the
    preset a caller would actually get was found, not merely where a file
    exists. ``TEST_MOCK`` is a shipped preset that follows the mock naming
    convention, kept a separate member rather than folded into ``BUNDLED`` so
    the product layer can exclude fixtures without matching on the id.
    """

    BUNDLED = "bundled"
    WORKSPACE = "workspace"
    TEST_MOCK = "test_mock"

    def visit(
        self,
        bundled: typing.Callable[[], T_Result],
        workspace: typing.Callable[[], T_Result],
        test_mock: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PresetOrigin.BUNDLED:
            return bundled()
        if self is PresetOrigin.WORKSPACE:
            return workspace()
        if self is PresetOrigin.TEST_MOCK:
            return test_mock()
