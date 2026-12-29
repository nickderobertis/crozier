

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegRequestWireFormat(enum.StrEnum):
    """
    Audio framing for websocket legs. `binary` ships raw PCM as WebSocket binary frames; `json_base64` wraps PCM as `{"type":"audio","audio":"<base64>"}` text frames (browser-friendly).
    """

    BINARY = "binary"
    JSON_BASE64 = "json_base64"

    def visit(self, binary: typing.Callable[[], T_Result], json_base64: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateLegRequestWireFormat.BINARY:
            return binary()
        if self is CreateLegRequestWireFormat.JSON_BASE64:
            return json_base64()
