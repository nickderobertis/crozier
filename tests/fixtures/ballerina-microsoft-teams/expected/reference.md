# Reference
## TeamsTeam
<details><summary><code>client.teams_team.<a href="src/fern/teams_team/client.py#L36-L154">create_team</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_team.create_team()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Team` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_team.<a href="src/fern/teams_team/client.py#L156-L197">get_team</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the properties and relationships of the specified team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_team.get_team(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_team.<a href="src/fern/teams_team/client.py#L199-L234">delete_team</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_team.delete_team(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_team.<a href="src/fern/teams_team/client.py#L236-L361">update_team</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties of the specified team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_team.update_team(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `Team` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TeamsChannel
<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L47-L123">list_all_channels</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of channels either in this team or shared with this team (incoming channels).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_all_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L125-L173">get_all_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List of channels either hosted in or shared with the team (incoming channels).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_all_channel(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L175-L216">count_all_channels</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_all_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L218-L294">list_channels</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of channels in this team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L296-L406">create_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new channel in a team, as specified in the request body. When you create a channel, the maximum length of the channel's displayName is 50 characters. This is the name that appears to the user in Microsoft Teams. If you're creating a private channel, you can add a maximum of 200 members.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `Channel` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L408-L456">get_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the properties and relationships of a channel. This method supports federation. Only a user who is a member of the shared channel can retrieve channel information.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L458-L502">delete_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L504-L620">update_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties of the specified channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `Channel` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L622-L704">list_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all members in a channel. This API supports all channel types, including shared channels. For shared channels, the response includes:
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_all_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L706-L771">create_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_all_member(
    team_id="teamId",
    channel_id="channelId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L773-L826">get_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of membership records associated with the channel, including both direct and indirect members of shared channels.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_all_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L828-L875">delete_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_all_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L877-L948">update_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_all_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L950-L996">count_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_all_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L998-L1041">add_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.add_channel_all_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1043-L1086">remove_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.remove_channel_all_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1088-L1170">list_channel_enabled_apps</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of the enabled apps in the specified channel within a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_enabled_apps(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1172-L1225">get_channel_enabled_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an enabled app in the specified channel within a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_enabled_app(
    team_id="teamId",
    channel_id="channelId",
    teams_app_id="teamsAppId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**teams_app_id:** `str` — The unique identifier of teamsApp
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1227-L1273">count_channel_enabled_apps</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_enabled_apps(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1275-L1323">get_channel_files_folder</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the metadata for the location where the files of a channel are stored. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_files_folder(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1325-L1369">get_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_files_folder_content(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[str]` — Format of the content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1371-L1402">update_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_channel_files_folder_content(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1404-L1448">delete_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_files_folder_content(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1450-L1532">list_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of members in a channel, including direct members of standard, private, and shared channels. Use the List allMembers API to retrieve both direct and indirect members of a shared channel. This method supports federation. Only a user who is a member of the shared channel can retrieve the channel member list.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1534-L1601">create_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a conversationMember to a channel. This operation is allowed only for channels with a membershipType value of private or shared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_member(
    team_id="teamId",
    channel_id="channelId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1603-L1656">get_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a conversationMember from a channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1658-L1707">delete_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a conversationMember from a channel. This operation is allowed only for channels with a membershipType value of private or shared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1709-L1782">update_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the role of a conversationMember in a channel. This operation is allowed only for channels with a membershipType value of private or shared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_member(
    team_id="teamId",
    channel_id="channelId",
    conversation_member_id="conversationMemberId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1784-L1830">count_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1832-L1875">add_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.add_channel_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1877-L1920">remove_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.remove_channel_members(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L1922-L2004">list_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of messages (without the replies) in a channel of a team.  To get the replies for a message, call the list message replies or the get message reply API.  This method supports federation. To list channel messages in application context, the request must be made from the tenant that the channel owner belongs to (represented by the tenantId property on the channel).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_messages(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2006-L2164">create_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a new chatMessage in the specified channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_message(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2166-L2219">get_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a single message or a message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2221-L2268">delete_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2270-L2436">update_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a chatMessage object. 
Except for the policyViolation property, all properties of a chatMessage can be updated in delegated permissions scenarios.
Only the policyViolation property of a chatMessage can be updated in application permissions scenarios. The update only works for chats where members are Microsoft Teams users. If one of the participants is using Skype, the operation fails. This method doesn't support federation. Only the user in the tenant who sent the message can perform data loss prevention (DLP) updates on the specified chat message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2438-L2526">list_channel_message_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_message_hosted_contents(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2528-L2593">create_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_message_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2595-L2659">get_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2661-L2718">delete_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2720-L2791">update_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_message_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2793-L2843">get_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_hosted_content_value(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2845-L2889">update_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_channel_message_hosted_content_value(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2891-L2950">delete_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message_hosted_content_value(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L2952-L3003">count_channel_message_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_message_hosted_contents(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3005-L3051">set_reaction_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.set_reaction_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3053-L3098">soft_delete_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.soft_delete_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3100-L3145">undo_soft_delete_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.undo_soft_delete_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3147-L3193">unset_reaction_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.unset_reaction_channel_message(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3195-L3283">list_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all the replies to a message in a channel of a team. This method lists only the replies of the specified message, if any. To get the message itself, call get channel message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_message_replies(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3285-L3449">create_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new reply to a chatMessage in a specified channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3451-L3515">get_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a single message or a message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3517-L3569">delete_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3571-L3739">update_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3741-L3835">list_channel_message_reply_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_message_reply_hosted_contents(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3837-L3908">create_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_message_reply_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3910-L3980">get_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_reply_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L3982-L4045">delete_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message_reply_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4047-L4124">update_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_message_reply_hosted_content(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4126-L4186">get_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_reply_hosted_content_value(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4188-L4237">update_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_channel_message_reply_hosted_content_value(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4239-L4304">delete_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_message_reply_hosted_content_value(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4306-L4368">count_channel_message_reply_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_message_reply_hosted_contents(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4370-L4426">set_reaction_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.set_reaction_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4428-L4478">soft_delete_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.soft_delete_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4480-L4530">undo_soft_delete_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.undo_soft_delete_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4532-L4588">unset_reaction_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.unset_reaction_channel_message_reply(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4590-L4641">count_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_message_replies(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4643-L4731">get_channel_message_replies_delta</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_message_replies_delta(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4733-L4789">reply_with_quote_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reply with quote to a single chat message or multiple chat messages in a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.reply_with_quote_channel_message_replies(
    team_id="teamId",
    channel_id="channelId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReplyWithQuoteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4791-L4837">count_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_messages(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4839-L4921">get_channel_messages_delta</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_messages_delta(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4923-L4969">reply_with_quote_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reply with quote to a single chat message or multiple chat messages in a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.reply_with_quote_channel_messages(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReplyWithQuoteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L4971-L5053">list_channel_tabs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of tabs in the specified channel within a team. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_channel_tabs(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5055-L5121">create_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add (pin) a tab to the specified channel within a team. The app must be preinstalled in the team and have the configurableTabs property defined in the app manifest.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_channel_tab(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamsTab` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5123-L5176">get_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the properties and relationships of the specified tab in a channel within a team. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_tab(
    team_id="teamId",
    channel_id="channelId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5178-L5227">delete_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes (unpins) a tab from the specified channel within a team. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_channel_tab(
    team_id="teamId",
    channel_id="channelId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5229-L5302">update_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties of the specified tab.
This API can be used to configure the content of the tab.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_channel_tab(
    team_id="teamId",
    channel_id="channelId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamsTab` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5304-L5357">get_channel_tab_teams_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The application that is linked to the tab. This can't be changed after tab creation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_channel_tab_teams_app(
    team_id="teamId",
    channel_id="channelId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5359-L5405">count_channel_tabs</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channel_tabs(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5407-L5448">count_channels</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5450-L5531">get_all_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve messages across all channels in a team, including text, audio, and video conversations. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_all_channel_messages(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — The payment model for the API
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5533-L5609">get_all_retained_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all retained messages across all channels in a team. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_all_retained_channel_messages(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5611-L5687">list_incoming_channels</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of incoming channels (channels shared with a team).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_incoming_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5689-L5737">get_incoming_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List of channels shared with the team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_incoming_channel(
    team_id="teamId",
    channel_id="channelId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `str` — The unique identifier of channel
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5739-L5780">count_incoming_channels</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_incoming_channels(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5782-L5825">get_primary_channel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the default channel, General, of a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5827-L5862">delete_primary_channel</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5864-L5972">update_primary_channel</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `Channel` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L5974-L6050">list_primary_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of membership records associated with the channel, including both direct and indirect members of shared channels.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_all_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6052-L6111">create_primary_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_all_member(
    team_id="teamId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6113-L6161">get_primary_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of membership records associated with the channel, including both direct and indirect members of shared channels.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_all_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6163-L6205">delete_primary_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_all_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6207-L6272">update_primary_channel_all_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_all_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6274-L6315">count_primary_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_all_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6317-L6355">add_primary_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.add_primary_channel_all_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6357-L6395">remove_primary_channel_all_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.remove_primary_channel_all_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6397-L6473">list_primary_channel_enabled_apps</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of enabled apps in the channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_enabled_apps(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6475-L6523">get_primary_channel_enabled_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of enabled apps in the channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_enabled_app(
    team_id="teamId",
    teams_app_id="teamsAppId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_app_id:** `str` — The unique identifier of teamsApp
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6525-L6566">count_primary_channel_enabled_apps</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_enabled_apps(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6568-L6611">get_primary_channel_files_folder</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Metadata for the location where the channel's files are stored.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_files_folder(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6613-L6652">get_primary_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_files_folder_content(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[str]` — Format of the content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6654-L6681">update_primary_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_primary_channel_files_folder_content(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6683-L6722">delete_primary_channel_files_folder_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The content stream, if the item represents a file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_files_folder_content(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6724-L6800">list_primary_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of membership records associated with the channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6802-L6861">create_primary_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_member(
    team_id="teamId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6863-L6911">get_primary_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of membership records associated with the channel.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6913-L6955">delete_primary_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L6957-L7022">update_primary_channel_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7024-L7065">count_primary_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7067-L7105">add_primary_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.add_primary_channel_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7107-L7145">remove_primary_channel_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.remove_primary_channel_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7147-L7223">list_primary_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of all the messages in the channel. A navigation property. Nullable.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_messages(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7225-L7375">create_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_message(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7377-L7425">get_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of all the messages in the channel. A navigation property. Nullable.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7427-L7469">delete_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7471-L7627">update_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7629-L7711">list_primary_channel_message_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_message_hosted_contents(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7713-L7772">create_primary_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_message_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7774-L7832">get_primary_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7834-L7881">delete_primary_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7883-L7948">update_primary_channel_message_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_message_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7950-L7995">get_primary_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_hosted_content_value(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L7997-L8032">update_primary_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_primary_channel_message_hosted_content_value(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8034-L8083">delete_primary_channel_message_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message_hosted_content_value(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8085-L8131">count_primary_channel_message_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_message_hosted_contents(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8133-L8174">set_reaction_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.set_reaction_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8176-L8212">soft_delete_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.soft_delete_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8214-L8250">undo_soft_delete_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.undo_soft_delete_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8252-L8293">unset_reaction_primary_channel_message</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.unset_reaction_primary_channel_message(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8295-L8377">list_primary_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replies for a specified message. Supports $expand for channel messages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_message_replies(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8379-L8535">create_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8537-L8590">get_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replies for a specified message. Supports $expand for channel messages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8592-L8639">delete_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8641-L8803">update_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8805-L8893">list_primary_channel_message_reply_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_message_reply_hosted_contents(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8895-L8960">create_primary_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_message_reply_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L8962-L9026">get_primary_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Content in a message hosted by Microsoft Teams - for example, images or code snippets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_reply_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9028-L9085">delete_primary_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message_reply_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9087-L9158">update_primary_channel_message_reply_hosted_content</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_message_reply_hosted_content(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChatMessageHostedContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9160-L9210">get_primary_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_reply_hosted_content_value(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9212-L9256">update_primary_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.teams_channel.update_primary_channel_message_reply_hosted_content_value(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — New media content
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9258-L9317">delete_primary_channel_message_reply_hosted_content_value</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The unique identifier for an entity. Read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_message_reply_hosted_content_value(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
    chat_message_hosted_content_id="chatMessageHostedContentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_hosted_content_id:** `str` — The unique identifier of chatMessageHostedContent
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9319-L9370">count_primary_channel_message_reply_hosted_contents</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_message_reply_hosted_contents(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9372-L9418">set_reaction_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.set_reaction_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9420-L9465">soft_delete_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.soft_delete_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9467-L9512">undo_soft_delete_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.undo_soft_delete_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9514-L9560">unset_reaction_primary_channel_message_reply</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.unset_reaction_primary_channel_message_reply(
    team_id="teamId",
    chat_message_id="chatMessageId",
    chat_message_id1="chatMessageId1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id1:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetReactionRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9562-L9608">count_primary_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_message_replies(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9610-L9692">get_primary_channel_message_replies_delta</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_message_replies_delta(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9694-L9744">reply_with_quote_primary_channel_message_replies</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reply with quote to a single chat message or multiple chat messages in a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.reply_with_quote_primary_channel_message_replies(
    team_id="teamId",
    chat_message_id="chatMessageId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**chat_message_id:** `str` — The unique identifier of chatMessage
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReplyWithQuoteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9746-L9787">count_primary_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_messages(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9789-L9865">get_primary_channel_messages_delta</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_messages_delta(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9867-L9908">reply_with_quote_primary_channel_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reply with quote to a single chat message or multiple chat messages in a chat.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.reply_with_quote_primary_channel_messages(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReplyWithQuoteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9910-L9986">list_primary_channel_tabs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of all the tabs in the channel. A navigation property.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.list_primary_channel_tabs(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L9988-L10046">create_primary_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.create_primary_channel_tab(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamsTab` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L10048-L10096">get_primary_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A collection of all the tabs in the channel. A navigation property.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_tab(
    team_id="teamId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L10098-L10140">delete_primary_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.delete_primary_channel_tab(
    team_id="teamId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L10142-L10206">update_primary_channel_tab</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.update_primary_channel_tab(
    team_id="teamId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamsTab` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L10208-L10256">get_primary_channel_tab_teams_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The application that is linked to the tab. This can't be changed after tab creation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.get_primary_channel_tab_teams_app(
    team_id="teamId",
    teams_tab_id="teamsTabId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_tab_id:** `str` — The unique identifier of teamsTab
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_channel.<a href="src/fern/teams_channel/client.py#L10258-L10299">count_primary_channel_tabs</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_channel.count_primary_channel_tabs(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TeamsConversationMember
<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L30-L106">list_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the conversationMember collection of a team. The membership IDs returned by the server must be treated as opaque strings. The client shouldn't try to parse or make assumptions about these resource IDs. In the future, membership results can include users from various tenants, as indicated in the response. Clients should avoid assuming that all members exclusively belong to the current tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.list_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L108-L169">create_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new conversationMember to a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.create_member(
    team_id="teamId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L171-L219">get_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a conversationMember from a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.get_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L221-L265">delete_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a conversationMember from a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.delete_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L267-L334">update_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the role of a conversationMember in a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.update_member(
    team_id="teamId",
    conversation_member_id="conversationMemberId",
    odata_type="@odata.type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**conversation_member_id:** `str` — The unique identifier of conversationMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L336-L377">count_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.count_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L379-L415">add_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.add_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_conversation_member.<a href="src/fern/teams_conversation_member/client.py#L417-L453">remove_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_conversation_member.remove_members(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddMembersRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TeamsTeamActions
<details><summary><code>client.teams_team_actions.<a href="src/fern/teams_team_actions/client.py#L32-L101">send_activity_notification</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send an activity feed notification in the scope of a team. For more information about sending notifications and the requirements for doing so, see
sending Teams activity notifications.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_team_actions.send_activity_notification(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teams_app_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**icon_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**chain_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**template_parameters:** `typing.Optional[typing.List[KeyValuePair]]` 
    
</dd>
</dl>

<dl>
<dd>

**recipient:** `typing.Optional[SendActivityNotificationRequestRecipient]` 
    
</dd>
</dl>

<dl>
<dd>

**topic:** `typing.Optional[SendActivityNotificationRequestTopic]` 
    
</dd>
</dl>

<dl>
<dd>

**activity_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**preview_text:** `typing.Optional[SendActivityNotificationRequestPreviewText]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TeamsTeamworkTag
<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L29-L105">list_tags</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of the tag objects and their properties.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.list_tags(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L107-L177">create_tag</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a standard tag for members in a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.create_tag(
    team_id_="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamworkTag` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L179-L227">get_tag</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read the properties and relationships of a tag object.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.get_tag(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L229-L273">delete_tag</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a tag object permanently.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.delete_tag(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L275-L351">update_tag</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties of a tag object.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.update_tag(
    team_id_="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamworkTag` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L353-L435">list_tag_members</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of the members of a standard tag in a team and their properties.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.list_tag_members(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[int]` — Show only the first n items
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` — Skip the first n items
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Include count of items
    
</dd>
</dl>

<dl>
<dd>

**orderby:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Order items by property values
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L437-L503">create_tag_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new teamworkTagMember object in a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.create_tag_member(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamworkTagMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L505-L563">get_tag_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the properties and relationships of a member of a standard tag in a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.get_tag_member(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
    teamwork_tag_member_id="teamworkTagMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_member_id:** `str` — The unique identifier of teamworkTagMember
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Select properties to be returned
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Expand related entities
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L565-L614">delete_tag_member</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a member from a standard tag in a team.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.delete_tag_member(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
    teamwork_tag_member_id="teamworkTagMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_member_id:** `str` — The unique identifier of teamworkTagMember
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — ETag
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L616-L686">update_tag_member</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.update_tag_member(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
    teamwork_tag_member_id="teamworkTagMemberId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_member_id:** `str` — The unique identifier of teamworkTagMember
    
</dd>
</dl>

<dl>
<dd>

**request:** `TeamworkTagMember` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L688-L734">count_tag_members</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.count_tag_members(
    team_id="teamId",
    teamwork_tag_id="teamworkTagId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**teamwork_tag_id:** `str` — The unique identifier of teamworkTag
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.teams_teamwork_tag.<a href="src/fern/teams_teamwork_tag/client.py#L736-L775">count_tags</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.teams_teamwork_tag.count_tags(
    team_id="teamId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_id:** `str` — The unique identifier of team
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search items by search phrases
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Filter items by property values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

