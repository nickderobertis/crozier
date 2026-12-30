

import typing

from .ats_answer_value_byte_size import AtsAnswerValueByteSize

AtsAnswerValue = typing.Union[str, typing.List[str], AtsAnswerValueByteSize]
