

import typing

from .extract_agent_update_data_schema_zero_value import ExtractAgentUpdateDataSchemaZeroValue

ExtractAgentUpdateDataSchema = typing.Union[
    typing.Dict[str, typing.Optional[ExtractAgentUpdateDataSchemaZeroValue]], str
]
