

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomEventVersionDraftChangeClass(enum.StrEnum):
    """
    How the draft differs from the live version.
    - `none`: nothing changed, so there is nothing to publish.
    - `minor`: purely additive — new payload fields or new graph nodes. Pinned consumers keep
      their exact shape once the additions are stripped.
    - `major`: an existing field's projection changed. The schema is unchanged, so only a
      version bump tells a pinned consumer that familiar fields now carry different values.
    - `blocked`: removals, retypes or loosened requiredness. These need a transformer only a
      human can author, or data that no longer travels with the event.
    """

    NONE = "none"
    MINOR = "minor"
    MAJOR = "major"
    BLOCKED = "blocked"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        major: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomEventVersionDraftChangeClass.NONE:
            return none()
        if self is CustomEventVersionDraftChangeClass.MINOR:
            return minor()
        if self is CustomEventVersionDraftChangeClass.MAJOR:
            return major()
        if self is CustomEventVersionDraftChangeClass.BLOCKED:
            return blocked()
