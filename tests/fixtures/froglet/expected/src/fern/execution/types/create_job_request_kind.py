

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateJobRequestKind(enum.StrEnum):
    """
    Job variant discriminator.
    """

    WASM = "wasm"
    OCI_WASM = "oci_wasm"
    EXECUTION = "execution"

    def visit(
        self,
        wasm: typing.Callable[[], T_Result],
        oci_wasm: typing.Callable[[], T_Result],
        execution: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateJobRequestKind.WASM:
            return wasm()
        if self is CreateJobRequestKind.OCI_WASM:
            return oci_wasm()
        if self is CreateJobRequestKind.EXECUTION:
            return execution()
