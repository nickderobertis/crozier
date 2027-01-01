

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Visibility(enum.StrEnum):
    """
    Who may open the app's addresses. `public` and `unlisted` open to anyone with the address. `private` opens to the people the platform lets see the app, its owner, an organization's members and the people its owner shared it with, after they sign in at the gate. On a create it is `public` in a personal account and `private` in an organization when absent.
    """

    PUBLIC = "public"
    UNLISTED = "unlisted"
    PRIVATE = "private"

    def visit(
        self,
        public: typing.Callable[[], T_Result],
        unlisted: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Visibility.PUBLIC:
            return public()
        if self is Visibility.UNLISTED:
            return unlisted()
        if self is Visibility.PRIVATE:
            return private()
