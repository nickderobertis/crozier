

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeCustomerByIdCustomerType(enum.StrEnum):
    """
    Specifies the party type. Encoded with allowable values: "Delegate" - Used for business accounts when user has delegated authority to access the account , "Joint" - Customer is a joint owner of the account "Sole" - Customer is the sole owner of the account
    """

    DELEGATE = "Delegate"
    JOINT = "Joint"
    SOLE = "Sole"

    def visit(
        self,
        delegate: typing.Callable[[], T_Result],
        joint: typing.Callable[[], T_Result],
        sole: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeCustomerByIdCustomerType.DELEGATE:
            return delegate()
        if self is CbuaeCustomerByIdCustomerType.JOINT:
            return joint()
        if self is CbuaeCustomerByIdCustomerType.SOLE:
            return sole()
