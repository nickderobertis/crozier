

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangelogRowTriggeredBy(enum.StrEnum):
    """
    What started the scrape. `sample` marks development seed data.
    Null on privacy-policy entries and on live rows written before the
    app recorded a trigger.
    """

    SCHEDULED = "scheduled"
    MANUAL = "manual"
    IMPORT = "import"
    WAYBACK = "wayback"
    SAMPLE = "sample"

    def visit(
        self,
        scheduled: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        import_: typing.Callable[[], T_Result],
        wayback: typing.Callable[[], T_Result],
        sample: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangelogRowTriggeredBy.SCHEDULED:
            return scheduled()
        if self is ChangelogRowTriggeredBy.MANUAL:
            return manual()
        if self is ChangelogRowTriggeredBy.IMPORT:
            return import_()
        if self is ChangelogRowTriggeredBy.WAYBACK:
            return wayback()
        if self is ChangelogRowTriggeredBy.SAMPLE:
            return sample()
