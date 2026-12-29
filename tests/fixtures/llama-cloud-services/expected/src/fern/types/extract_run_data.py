

import typing

from .extract_run_data_one_item_value import ExtractRunDataOneItemValue
from .extract_run_data_zero_value import ExtractRunDataZeroValue

ExtractRunData = typing.Union[
    typing.Dict[str, typing.Optional[ExtractRunDataZeroValue]],
    typing.List[typing.Dict[str, typing.Optional[ExtractRunDataOneItemValue]]],
]
