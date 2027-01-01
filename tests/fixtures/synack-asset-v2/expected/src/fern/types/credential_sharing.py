

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialSharing(enum.StrEnum):
    """
    Determines the limits on users that may be assigned; "one" permits only one user to be assigned, "many" places no limit, and "all" prevents any users to explicitly assigned as all users are implicitly allowed to use the credential.
    """

    ONE = "one"
    MANY = "many"
    ALL = "all"

    def visit(
        self,
        one: typing.Callable[[], T_Result],
        many: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CredentialSharing.ONE:
            return one()
        if self is CredentialSharing.MANY:
            return many()
        if self is CredentialSharing.ALL:
            return all_()
