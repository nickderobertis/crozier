

import typing

from ...types.teamwork_activity_topic import TeamworkActivityTopic

SendActivityNotificationRequestTopic = typing.Union[
    TeamworkActivityTopic, typing.Optional[typing.Dict[str, typing.Any]]
]
