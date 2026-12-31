# Reference
## Manage Spaces
<details><summary><code>client.manage_spaces.<a href="src/fern/manage_spaces/client.py#L37-L111">get_spaces</a>(...) -> typing.List[Space]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the spaces, which the current authenticated user has access to.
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

client.manage_spaces.get_spaces()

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

**content_updated_at:** `typing.Optional[str]` 

Additional space filter which compares the space's contentUpdatedAt timestamp with the one specified in the query, resulting in a subset of spaces.
The format should follow the specification below
  * ?contentUpdatedAt=timestamp

The available operators are:
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
    
</dd>
</dl>

<dl>
<dd>

**include_connectors:** `typing.Optional[bool]` — If set to _true_, the connectors for each space are included in the response.
    
</dd>
</dl>

<dl>
<dd>

**include_rights:** `typing.Optional[bool]` — If set to _true_, the access rights for each space are included in the response.
    
</dd>
</dl>

<dl>
<dd>

**owner:** `typing.Optional[str]` 

Define the owner(s) of spaces to be shown in the response.
Possible values are:

* __me__ (_The default value;_ Show only the spaces being owned by the current user),
* __(someOwnerId)__ (_Only for shared spaces:_ Explicitly only show spaces belonging to the specified user),
* __others__ (Show only the spaces having been shared _excluding the own ones_),
* __*__ (Show all spaces the current user has access to)
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — Filter for spaces with the given tag.
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[str]` — Filter for spaces with the given region.
    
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

<details><summary><code>client.manage_spaces.<a href="src/fern/manage_spaces/client.py#L113-L271">post_space</a>(...) -> Space</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new space.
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

client.manage_spaces.post_space(
    title="My Demo Space",
    description="Description as markdown",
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

**request:** `Space` 
    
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

<details><summary><code>client.manage_spaces.<a href="src/fern/manage_spaces/client.py#L273-L302">get_space</a>(...) -> Space</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the space definition.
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

client.manage_spaces.get_space(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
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

<details><summary><code>client.manage_spaces.<a href="src/fern/manage_spaces/client.py#L304-L335">delete_space</a>(...) -> typing.Optional[Space]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a space configuration. The data of the space may or may not be deleted, depending on the underlying storage provider.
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

client.manage_spaces.delete_space(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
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

<details><summary><code>client.manage_spaces.<a href="src/fern/manage_spaces/client.py#L337-L501">patch_space</a>(...) -> Space</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a space.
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

client.manage_spaces.patch_space(
    space_id="spaceId",
    title="My Demo Space",
    description="Description as markdown",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Space` 
    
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

## Manage Branches
<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L29-L60">get_branches</a>(...) -> typing.List[Branch]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the branches of the specified space.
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

client.manage_branches.get_branches(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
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

<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L62-L116">post_branch</a>(...) -> Branch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a branch, which points to a version of the space or to a version of another branch.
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

client.manage_branches.post_branch(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Branch` 
    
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

<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L118-L153">get_branch</a>(...) -> Branch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Branch by ID for the specified space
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

client.manage_branches.get_branch(
    space_id="spaceId",
    branch_id="branchId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**branch_id:** `str` — The unique identifier of the branch.
    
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

<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L155-L208">exec_branch_operation</a>(...) -> Branch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Execute an operation on the specified branch. Supported operation types are:

- Merge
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

client.manage_branches.exec_branch_operation(
    space_id="spaceId",
    branch_id="branchId",
    type="Merge",
    target_branch_id="main",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**branch_id:** `str` — The unique identifier of the branch.
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` — The type is: `Merge`
    
</dd>
</dl>

<dl>
<dd>

**target_branch_id:** `typing.Optional[str]` — The ID of the branch into which to merge this branch.
    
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

<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L210-L245">delete_branch</a>(...) -> Branch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a branch.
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

client.manage_branches.delete_branch(
    space_id="spaceId",
    branch_id="branchId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**branch_id:** `str` — The unique identifier of the branch.
    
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

<details><summary><code>client.manage_branches.<a href="src/fern/manage_branches/client.py#L247-L309">patch_branch</a>(...) -> Branch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the ID or the baseRef of a branch. Changing the base reference of a branch performs a "rebase"-operation. Under some circumstances such an operation can take a bit longer than usual, in that case a special response will be sent which contains a token to check the status of the operation.
Depending on the content of the branch, there can be conflicts during a "rebase"-operation. In that case the response will be a conflict-response which contains a description of the occurred conflicts. These conflicts then have to be solved in order to continue with the "rebase"-operation.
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

client.manage_branches.patch_branch(
    space_id="spaceId",
    branch_id="branchId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**branch_id:** `str` — The unique identifier of the branch.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Branch` 
    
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

## Manage Changesets
<details><summary><code>client.manage_changesets.<a href="src/fern/manage_changesets/client.py#L26-L170">get_changesets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a subset of existing Changesets from the space's history.
The subset can be defined either by a "startVersion" and an "endVersion"
or by providing a version ref that references a version range of
a specific branch: e.g., "main:5..6" or "myBranch:0..HEAD".


The version range can be specified using the `versionRef` query-parameter as follows:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).


Each successful write transaction to the space is stored as one single Changeset,
which can contain modifications applied to one or more features.


The response payload may be split in multiple pages. The next page token is written in the
property 'nextPageToken', which then can be used to retrieve the next page using the
'pageToken' parameter on the next call.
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

client.manage_changesets.get_changesets(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
</dd>
</dl>

<dl>
<dd>

**start_version:** `typing.Optional[int]` 

`[Deprecated]` Please define the version range using the versionRef query parameter.


Defines the start of the version-range [version >= startVersion].
    
</dd>
</dl>

<dl>
<dd>

**end_version:** `typing.Optional[int]` 

`[Deprecated]` Please define the version range using the versionRef query parameter.


Defines the end of the version-range [version <= endVersion].
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The page token where the iteration continues.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` — Filter the results per author.
    
</dd>
</dl>

<dl>
<dd>

**start_time:** `typing.Optional[int]` — Filter changesets by creation time. Start time in milliseconds since the UNIX epoch (exclusive).
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — Filter changesets by creation time. End time in milliseconds since the UNIX epoch (inclusive).
    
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

<details><summary><code>client.manage_changesets.<a href="src/fern/manage_changesets/client.py#L172-L215">delete_changesets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes one or more Changesets which are older than the specified version. The query parameter "version" must be an integer, bigger than 0 and the comparator must be one of the below list:
  - <
  - =lt=


Example: To remove changesets older than version number 10, a DELETE /spaces/{spaceId}/changesets?version=lt=10 could be executed.

The service will begin the process to remove the versions from version 9 until the version 0. During the deletion process, newer versions can be created and won't be affected.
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

client.manage_changesets.delete_changesets(
    space_id="spaceId",
    version="version",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 

The query parameter used to specify the versions to be deleted. The value must be an integer, bigger than 1, and the comparator should be one of the below list:
  - <
  - =lt=
    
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

<details><summary><code>client.manage_changesets.<a href="src/fern/manage_changesets/client.py#L217-L267">get_changeset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves one Changeset from the space by version.
Each successful write transaction to the space is stored as one single Changeset, which can contain modifications applied to one or more features.
The response payload may be split in multiple pages, next page is written in the property 'nextPageToken', which then, can be retrieved by using the 'pageToken' parameter.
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

client.manage_changesets.get_changeset(
    space_id="spaceId",
    version="version",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — The version of a Changeset.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The page token where the iteration continues.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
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

<details><summary><code>client.manage_changesets.<a href="src/fern/manage_changesets/client.py#L269-L300">get_changeset_statistics</a>(...) -> ChangesetStatisticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

NOTE: This endpoint is <b>deprecated</b>. Use <code>/spaces/{spaceId}/statistics</code> instead to gather information about the min / max version of a space.<br /><br /> Returns statistics about changesets.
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

client.manage_changesets.get_changeset_statistics(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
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

## Manage Tags
<details><summary><code>client.manage_tags.<a href="src/fern/manage_tags/client.py#L29-L70">list_tags</a>(...) -> typing.List[Tag]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List tags available in the space.
List can include system tags when includeSystemTags parameter is set to true.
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

client.manage_tags.list_tags(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**include_system_tags:** `typing.Optional[bool]` — If set to _true_, the tags which are marked as 'system tags' are included in the response.
    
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

<details><summary><code>client.manage_tags.<a href="src/fern/manage_tags/client.py#L72-L145">create_tag</a>(...) -> Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a tag, which points to a version of the space.
If a version is not provided when creating the tag, then the current HEAD version will be referenced.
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

client.manage_tags.create_tag(
    space_id_="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Tag` 
    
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

<details><summary><code>client.manage_tags.<a href="src/fern/manage_tags/client.py#L147-L180">get_tag</a>(...) -> Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a tag.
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

client.manage_tags.get_tag(
    space_id="spaceId",
    tag_id="tagId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `str` — The id of the tag.
    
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

<details><summary><code>client.manage_tags.<a href="src/fern/manage_tags/client.py#L182-L215">delete_tag</a>(...) -> Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a tag.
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

client.manage_tags.delete_tag(
    space_id="spaceId",
    tag_id="tagId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `str` — The id of the tag.
    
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

<details><summary><code>client.manage_tags.<a href="src/fern/manage_tags/client.py#L217-L295">update_tag</a>(...) -> Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the version of a tag.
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

client.manage_tags.update_tag(
    space_id_="spaceId",
    tag_id="tagId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `str` — The id of the tag.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Tag` 
    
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

## Read Features
<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L48-L176">get_features</a>(...) -> FeatureCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all the features found for the provided list of IDs. The response is always a FeatureCollection, even if there are no features with the provided IDs.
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

client.read_features.get_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
  * id=value1,value2
  * id=value1&id=value2


not required when eraseContent=true is used.
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeaturesRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` — Filter the results per author.
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L178-L313">get_feature</a>(...) -> Feature</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the feature with the provided identifier.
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

client.read_features.get_feature(
    space_id="spaceId",
    feature_id="featureId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `str` — The unique identifier of a feature in the space.
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeatureRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 

The query parameter used to specify the version of a feature or feature collection to be loaded.

Multiple versions of the same feature can be loaded when the value star '*' is used. Example:

/features?id=F1,F2&version=*
or
/features/F1?version=*
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` — Filter the results per author.
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L315-L368">get_statistics</a>(...) -> Statistics</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns statistical information about this space.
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

client.read_features.get_statistics(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetStatisticsRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L370-L677">get_features_by_b_box</a>(...) -> FeatureCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the features which are inside a bounding box stipulated by west, north, east and south parameters.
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

client.read_features.get_features_by_b_box(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**west:** `typing.Optional[float]` — The longitude in WGS'84 decimal degree (-180 to +180) of the west (left) border of the bounding box.
    
</dd>
</dl>

<dl>
<dd>

**north:** `typing.Optional[float]` — The latitude in WGS'84 decimal degree (-90 to +90) of the north (top) border of the bounding box.
    
</dd>
</dl>

<dl>
<dd>

**east:** `typing.Optional[float]` — The longitude in WGS'84 decimal degree (-180 to +180) of the east (right) border of the bounding box.
    
</dd>
</dl>

<dl>
<dd>

**south:** `typing.Optional[float]` — The latitude in WGS'84 decimal degree (-90 to +90) of the south (bottom) border of the bounding box.
    
</dd>
</dl>

<dl>
<dd>

**clip:** `typing.Optional[bool]` — If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

The format should follow the specification below
  * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

While in the following example
  * ?p.property_name_1=value_1,value_2


The resulting Features list contains all elements having value_1 OR value_2.

Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
  * ?p.property_name_1>=10
  * ?p.property_name_1=gte=10


The available operators are:
  - "=" - equals
  - "!=" - not equals
  - "=.null" - is null
  - "!=.null" - is not null
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
  - "@>" or "=cs=" - Array contains
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**clustering:** `typing.Optional[GetFeaturesByBBoxRequestClustering]` 

The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
Possible values are:

  * "hexbin"

    The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
    Each hexagon has an address being described by the H3 addressing scheme.
    For more information on this topic see: https://eng.uber.com/h3/

  * "quadbin"

    The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
    and count the features in it. This clustering mode works also for very large spaces and
    can be used for getting an overview where data is present in a given space. Furthermore,
    a property filter on one property is applicable.
    
</dd>
</dl>

<dl>
<dd>

**clustering_params:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Some parameters for the chosen clustering algorithm.

Depending on the chosen clustering algorithm, there could be different mandatory and/or
optional parameters to specify the behavior of the algorithm.

### Clustering-Parameter reference

NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

**Clustering-type: "hexbin":**

There are several parameters needed by the H3 based hexbin algorithm.
For more information on this topic see: https://eng.uber.com/h3/

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
| resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
| relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
| property    | String  | NO        | A property of the original features for which to calculate statistics |
| pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
| singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
| sampling    | String  | NO        | samplingratio of underlying dataset  |
|             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

**Clustering-type: "quadbin":**

There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
| noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
| resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
| countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
|             |         |           | real = real feature counts. Best accuracy, but slow.                  |
|             |         |           |     Not recommended for big result sets                       |
|             |         |           |                                                                       |
|             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
|             |         |           |     Recommended for big result sets                           |
|             |         |           |                                                                       |
|             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
|             |         |           |     If the estimation is low a real count gets applied. Fits to the |
|             |         |           |     most use cases                                        |
|             |         |           |                                                                       |
|             |         |           | bool = test if data exists in tile but does not count features  |
|             |         |           |     The returned count property set to 1, for non empty tiles |
    
</dd>
</dl>

<dl>
<dd>

**tweaks:** `typing.Optional[GetFeaturesByBBoxRequestTweaks]` 

Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
Possible values are:

  * "sampling"
    Delivery of geometry distributed data-samples.

  * "simplification"
    Delivery of simplified geometries
    
</dd>
</dl>

<dl>
<dd>

**tweaks_params:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

### Tweaks-Parameter reference

**Tweaks-type: "sampling":**

With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| algorithm   | String  | NO        | distribution, geometrysize     |
| strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

**Tweaks-type: "simplification":**

With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
| strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

**Tweaks-type: "ensure":**

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
| samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeaturesByBBoxRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L679-L1004">get_features_by_tile</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the features selected by tile type and tile id.

One of the tile types can be used:
  * quadkey
  * web
  * tms
  * here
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
from fern.read_features import GetFeaturesByTileRequestType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.read_features.get_features_by_tile(
    space_id="spaceId",
    type=GetFeaturesByTileRequestType.QUADKEY,
    tile_id="tileId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**type:** `GetFeaturesByTileRequestType` — The type of tile identifier. "quadkey" - Virtual Earth, "web" - Web Mercator, "tms" - OSGEO Tile Map Service, "here" - Here Tile Schema.
    
</dd>
</dl>

<dl>
<dd>

**tile_id:** `str` — The tile identifier can be provided as quadkey (__1__), Web Mercator level,x,y coordinates (__1_1_0__) or OSGEO Tile Map Service level,x,y (__1_1_0__).
    
</dd>
</dl>

<dl>
<dd>

**clip:** `typing.Optional[bool]` — If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

The format should follow the specification below
  * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

While in the following example
  * ?p.property_name_1=value_1,value_2


The resulting Features list contains all elements having value_1 OR value_2.

Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
  * ?p.property_name_1>=10
  * ?p.property_name_1=gte=10


The available operators are:
  - "=" - equals
  - "!=" - not equals
  - "=.null" - is null
  - "!=.null" - is not null
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
  - "@>" or "=cs=" - Array contains
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**clustering:** `typing.Optional[GetFeaturesByTileRequestClustering]` 

The clustering algorithm to apply to the data within the result. Providing this query parameter, the data is returned in a clustered way. This means the data is not necessarily returned in its original shape or with its original properties.
Depending on the chosen clustering algorithm, there could be different mandatory and/or optional parameters to specify the behavior of the algorithm.
Possible values are:

  * "hexbin"

    The hexbin algorithm divides the world in hexagonal "bins" on a specified resolution.
    Each hexagon has an address being described by the H3 addressing scheme.
    For more information on this topic see: https://eng.uber.com/h3/

  * "quadbin"

    The quadbin algorithm takes the geometry input from the request (for example, quadkey / bbox..)
    and count the features in it. This clustering mode works also for very large spaces and
    can be used for getting an overview where data is present in a given space. Furthermore,
    a property filter on one property is applicable.
    
</dd>
</dl>

<dl>
<dd>

**clustering_params:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Some parameters for the chosen clustering algorithm.

Depending on the chosen clustering algorithm, there could be different mandatory and/or
optional parameters to specify the behavior of the algorithm.

### Clustering-Parameter reference

NOTE: The actual query parameters in the URL look like: `?clustering.aParameterName=aValue`

**Clustering-type: "hexbin":**

There are several parameters needed by the H3 based hexbin algorithm.
For more information on this topic see: https://eng.uber.com/h3/

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| absoluteResolution  | Number  | NO        | integer, The H3 hexagon resolution [0,13]                      |
| resolution  | Number  | NO        | deprecated, renamed to absoluteResolution                             |
| relativeResolution | Number  | NO        | integer value [-2,2] to be added to current used resolution  |
| property    | String  | NO        | A property of the original features for which to calculate statistics |
| pointmode   | Boolean | NO        | retuns the centroid of hexagons as geojson feature                    |
| singlecoord | Boolean | NO        | force to evaluate the first object coordinate only (default: false)   |
| sampling    | String  | NO        | samplingratio of underlying dataset  |
|             |         |           | string value [off (1/1), low (1/8), lowmed (1/32), med (1/128), medhigh (1/1024), high (1/4096)] (default: off) |

**Clustering-type: "quadbin":**

There are several parameters needed by the quadbin algorithm. You can use one property filter in combination.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| relativeResolution | Number  | NO        | integer, The quad resolution [0,4]                                             |
| noBuffer    | Boolean | NO        | do not place a buffer around quad polygons, default: false            |
| resolution  | Number  | NO        | deprecated, renamed to resolutionRelative             |
| countmode   | String  | NO        | [real, estimated, mixed, bool]                                    |
|             |         |           | real = real feature counts. Best accuracy, but slow.                  |
|             |         |           |     Not recommended for big result sets                       |
|             |         |           |                                                                       |
|             |         |           | estimated = estimated feature counts. Low accuracy, but very fast      |
|             |         |           |     Recommended for big result sets                           |
|             |         |           |                                                                       |
|             |         |           | mixed (default) = estimated feature counts combined with real ones.   |
|             |         |           |     If the estimation is low a real count gets applied. Fits to the |
|             |         |           |     most use cases                                        |
|             |         |           |                                                                       |
|             |         |           | bool = test if data exists in tile but does not count features  |
|             |         |           |     The returned count property set to 1, for non empty tiles |
    
</dd>
</dl>

<dl>
<dd>

**tweaks:** `typing.Optional[GetFeaturesByTileRequestTweaks]` 

Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.
Possible values are:

  * "sampling"
    Delivery of geometry distributed data-samples.

  * "simplification"
    Delivery of simplified geometries
    
</dd>
</dl>

<dl>
<dd>

**tweaks_params:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Providing this query parameter only a subset of the data will be returned. This can be used for rendering higher zoom levels.

### Tweaks-Parameter reference

**Tweaks-type: "sampling":**

With the strength parameter it is possibile to control the behavior of the tweaks-sampling algorithm.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| algorithm   | String  | NO        | distribution, geometrysize     |
| strength    | String  | NO        | Use presets: low, lowmed, med, medhigh, high or define strengh in percentage 1-100     |

**Tweaks-type: "simplification":**

With the strength parameter it is possibile to control the behavior of the tweaks-simplification algorithm.

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| algorithm   | String  | NO        | grid, gridbytilelevel, simplifiedkeeptopology, simplified, merge, linemerge |
| strength    | String  | NO        | Use presets: low, med, high or define strengh in percentage 1-100     |

**Tweaks-type: "ensure":**

| Parameter   | Type    | Mandatory | Meaning                                                               |
|-------------|---------|-----------|-----------------------------------------------------------------------|
| defaultselection | boolean  | NO        | use standard selection behaviour  [default: false]              |
| samplingthreshold | Number  | NO        | integer 10-100, size of samples (x1000) [default: 10]           |
    
</dd>
</dl>

<dl>
<dd>

**margin:** `typing.Optional[int]` — Margin in pixels on the respective projected level around the tile. Default is 0.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[GetFeaturesByTileRequestMode]` 

Optimize resultset and geometries for dispaly. mode = [raw|viz]

Note: when using mode=viz, the value of "limit" parameter will be set to its max value (100000) if not specified otherwise.
    
</dd>
</dl>

<dl>
<dd>

**viz_sampling:** `typing.Optional[GetFeaturesByTileRequestVizSampling]` 

Choose sampling strength in case of mode = viz.
vizSampling = [low|med|high|off] - default: med.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeaturesByTileRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L1006-L1213">get_features_by_spatial</a>(...) -> FeatureCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the features which are inside the specified radius.
The origin radius point is calculated based either on latitude & longitude or by
specifying a features geometry. As third option it is possible to use a H3 index
as input geometry.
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

client.read_features.get_features_by_spatial(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**lat:** `typing.Optional[float]` — The latitude in WGS'84 decimal degree (-90 to +90) of the center Point.
    
</dd>
</dl>

<dl>
<dd>

**lon:** `typing.Optional[float]` — The longitude in WGS'84 decimal degree (-180 to +180) of the center Point.
    
</dd>
</dl>

<dl>
<dd>

**ref_space_id:** `typing.Optional[str]` 

The space where the feature, referenced by refFeatureId, is stored.
Required if refFeatureId is used.
    
</dd>
</dl>

<dl>
<dd>

**ref_feature_id:** `typing.Optional[str]` 

The unique identifier of a feature in the referenced space.
The feature's geometry is used as a reference in the spatial search.
    
</dd>
</dl>

<dl>
<dd>

**h3index:** `typing.Optional[str]` — H3 index
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[int]` — Radius in meters which defines the diameter of the search request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**clip:** `typing.Optional[bool]` — If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

The format should follow the specification below
  * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

While in the following example
  * ?p.property_name_1=value_1,value_2


The resulting Features list contains all elements having value_1 OR value_2.

Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
  * ?p.property_name_1>=10
  * ?p.property_name_1=gte=10


The available operators are:
  - "=" - equals
  - "!=" - not equals
  - "=.null" - is null
  - "!=.null" - is not null
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
  - "@>" or "=cs=" - Array contains
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeaturesBySpatialRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L1215-L1393">get_features_by_spatial_post</a>(...) -> FeatureCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the features which are inside the specified radius.
The origin point is calculated based on the geometry provided as payload.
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

client.read_features.get_features_by_spatial_post(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Geometry` 
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[int]` — Radius in meters which defines the diameter of the search request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**clip:** `typing.Optional[bool]` — If set to _true_ the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

The format should follow the specification below
  * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

While in the following example
  * ?p.property_name_1=value_1,value_2


The resulting Features list contains all elements having value_1 OR value_2.

Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
  * ?p.property_name_1>=10
  * ?p.property_name_1=gte=10


The available operators are:
  - "=" - equals
  - "!=" - not equals
  - "=.null" - is null
  - "!=.null" - is not null
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
  - "@>" or "=cs=" - Array contains
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[GetFeaturesBySpatialPostRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L1395-L1567">search_for_features</a>(...) -> FeatureCollection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Searches for features in the space. The results are unordered and the request does not allow continuation of the search, which is the main difference when compared to the _iterate_ request.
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

client.read_features.search_for_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Additional feature filters which compare the feature's property value with the one specified in the query, resulting in a subset of features.

The usage of multiple property names represents an AND operation. The usage of a comma (,) separating the properties values, represents an OR operation.

Properties initiated with 'f.' are used to access values which are added by default in the stored feature. The possible values are: 'f.id', 'f.createdAt', 'f.updatedAt'.

Properties initiated with 'p.' are used to access values in the stored feature which are under the 'properties' property. Use it as a shorthand accessor for 'properties' values.

The format should follow the specification below
  * ?p.property_name_1=property_value_1&f.special_property_name_1=special_property_value_1


For example, the above query, the Features are filtered by 'property' AND 'special property' equals to their respective values.

While in the following example
  * ?p.property_name_1=value_1,value_2


The resulting Features list contains all elements having value_1 OR value_2.

Additionally, to the operators used in the examples above, the query can be written, with the same semantic, by using the long operators: "=gte=", "=lte=", "=gt=", "=lt=" and "=cs=". The following queries yield the same result:
  * ?p.property_name_1>=10
  * ?p.property_name_1=gte=10


The available operators are:
  - "=" - equals
  - "!=" - not equals
  - "=.null" - is null
  - "!=.null" - is not null
  - ">=" or "=gte=" - greater than or equals
  - "<=" or "=lte=" - less than or equals
  - ">" or "=gt=" - greater than
  - "<" or "=lt=" - less than
  - "@>" or "=cs=" - Array contains
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[SearchForFeaturesRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` — Filter the results per author.
    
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

<details><summary><code>client.read_features.<a href="src/fern/read_features/client.py#L1569-L1717">iterate_features</a>(...) -> FeatureCollectionIterable</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Iterates all of the features in the space. The features in the response are ordered so that no feature is returned twice. If there are more features which could be loaded, the response FeatureCollection contains the root attribute _handle_. The value of this attribute can be passed as a query parameter for the following request in order to continue the iteration from the marked position.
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

client.read_features.iterate_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of features in the response. Default is _30000_. Hard limit is _100000_.
    
</dd>
</dl>

<dl>
<dd>

**selection:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A list of properties to be returned in the features result list. Multiple attributes can be
specified by using comma(,).

Example: ?selection=p.name,p.capacity,p.color,rootpropertyname
  - !geometry : special value to omit geometries
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Specifies the sort order by a list of properties. Ascending assumed if no sort direction (:asc, :desc) is specified

Example: ?sort=p.name:asc,p.color:desc
    
</dd>
</dl>

<dl>
<dd>

**part:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` 

Requests disjunct parts of iteration results (used with sort). List of two integers "part,total".
part=1,4 read as first part out of 4, ... until part=4,4 .

Example: ?part=7,9
    
</dd>
</dl>

<dl>
<dd>

**skip_cache:** `typing.Optional[bool]` — If set to _true_ the response is not returned from cache. Default is _false_.
    
</dd>
</dl>

<dl>
<dd>

**handle:** `typing.Optional[str]` — The handle to continue the iteration.
    
</dd>
</dl>

<dl>
<dd>

**force2d:** `typing.Optional[bool]` — If set to _true_ the features in the response have only X's and Y's as coordinates.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[IterateFeaturesRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The query parameter used to specify the version of a feature or feature collection to be loaded.
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

## Write Features
<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L38-L212">post_features</a>(...) -> typing.Optional[FeatureCollectionModification]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This method allows to create, update and delete features. The behavior of the POST handler is controlled by three query parameters described in detail below. The name of the parameter reflects a condition to be matched. Its value reflects the corresponding action to be performed for this case.

If no values are provided, the request is handled with the default values:

```

ne=create&e=patch&transactional=true

```

The three parameters and their possible values are:

### _ne_ - If Not Exists

If no feature with the provided ID exists, or if the provided feature contains no ID, then one of the following actions can be used:

* __create__  (default) - A new object is created.

* __retain__ - No action is executed, allowing the execution of the batch operation to continue, even if the _transactional_ parameter is set to _true_.

* __error__ - If no object with the provided ID exists, an error is raised, which would result in the whole batch operation to be aborted, if the _transactional_ parameter is set to _true_.

### _e_ - If Exists

If an object with the provided ID exists, and _history_ is enabled for the space, there are 2 states which could be taken into account:

    1. The __ORIGIN__ state - the state that the client received and modified. The state is retrieved by using the value of the NS attribute _version_.

    2. The __HEAD__ state - the current state of the object in the space, including any changes applied to it in the meantime.


The possible operations in detail:

* __patch__  (default) - The feature object is handled as a _partial update object_. Therefore it could contain only the properties, which should be modified. Properties, which do not exist in the HEAD state of the object are inserted, the values for all existing properties are updated, unless the value of the property is set to _null_ , which will result in the property being removed from the object.

    If an _ORIGIN_ state is specified in the _partial update object_ and it is not the same as the _HEAD_ state, the patch is applied to the _HEAD_ state, but only in case that the differnce between _ORIGIN_ and _HEAD_ contains no conflicting changes( i.e. only different properties were modified ). Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

* __replace__ - If an object with the provided ID exists, it will be replaced with the provided feature object. If the _ORIGIN_ state is specified in the provided feature and differs from the _HEAD_ state, then a error is raised.

* __merge__ - The provided feature object is handled as a full object version and not a partial update. If an _ORIGIN_ state is specified in the feature and it is not the same as the _HEAD_ state, the difference between the _ORIGIN_ state and provided version to the _HEAD_ state, but only in the case that the difference between _ORIGIN_ and _HEAD_ contains no conflicting changes. Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

* __delete__ - The feature with the provided is deleted.

* __retain__ - The current state of the feature is retained and included in the response.

* __error__ - Raises an error, if the object already exists.

### transactional - Transactional batch operation

Defines, if modifying of the features, is executed as a single transactional batch operation (_true_:default) or as independent operations (_false_).
There is a limit of 10 megs of data allowed for this operation.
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

client.write_features.post_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `FeatureCollection` 
    
</dd>
</dl>

<dl>
<dd>

**e:** `typing.Optional[PostFeaturesRequestE]` — The action to execute, when a feature with the provided ID exists. Default is _patch_.
    
</dd>
</dl>

<dl>
<dd>

**ne:** `typing.Optional[PostFeaturesRequestNe]` — The action to execute, when a feature with the provided ID does not exist or the feature contains no ID. Default is _create_.
    
</dd>
</dl>

<dl>
<dd>

**cr:** `typing.Optional[PostFeaturesRequestCr]` — The resolution strategy when a conflicting update of the same attribute occurs. To keep the value of the head state select _retain_. To overwrite the value of the head state select _replace_. To abort the entry update select _error_.
    
</dd>
</dl>

<dl>
<dd>

**transactional:** `typing.Optional[bool]` — Defines, if this is a transactional operation. Default is _true_.
    
</dd>
</dl>

<dl>
<dd>

**prefix_id:** `typing.Optional[str]` — If set all feature IDs are prefixed with the provided string.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[PostFeaturesRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L214-L295">put_features</a>(...) -> typing.Optional[FeatureCollectionModification]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or replace the provided features.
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

client.write_features.put_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `FeatureCollection` 
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L297-L413">delete_features</a>(...) -> typing.Optional[FeatureCollectionModification]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the features with the provided ids.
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

client.write_features.delete_features(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
  * id=value1,value2
  * id=value1&id=value2


not required when eraseContent=true is used.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[DeleteFeaturesRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
</dd>
</dl>

<dl>
<dd>

**erase_content:** `typing.Optional[bool]` 

false - [default]

true  - erase, wipe all content
    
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

<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L415-L520">put_feature</a>(...) -> Feature</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or replaces a feature in the space.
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

client.write_features.put_feature(
    space_id="spaceId",
    feature_id="featureId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `str` — The unique identifier of a feature in the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Feature` 
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L522-L622">delete_feature</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing feature.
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

client.write_features.delete_feature(
    space_id="spaceId",
    feature_id="featureId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `str` — The unique identifier of a feature in the space.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[DeleteFeatureRequestContext]` 

The context where the operation will be performed on a composite space.
If not specified, the operation occurs based on the extension rules.
For additional information, see Space.extends.

Available context are:
|Context|Description|
|-------|-----------|
|default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
|extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
|super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

<details><summary><code>client.write_features.<a href="src/fern/write_features/client.py#L624-L729">patch_feature</a>(...) -> Feature</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patches an existing feature.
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

client.write_features.patch_feature(
    space_id="spaceId",
    feature_id="featureId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `str` — The unique identifier of a feature in the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Feature` 
    
</dd>
</dl>

<dl>
<dd>

**version_ref:** `typing.Optional[str]` 

The query parameter used to specify the target version reference when reading or writing features.
A reference describes a target tag or a branch and/or a version within that target branch.

Default is: `main:HEAD`

<br>
Version references have the following syntax:

<br>
`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

<br>
The "main"-branch is pointing to the space itself as it has been created in the first place.
Defining the branch as part of the reference only becomes necessary if further
branches have been created for the space, which should be addressed by the ref.

<br>
Depending on the use-case it can be necessary to specify a range of versions rather than
only one version. In such a case the version part of the Ref would look like:
`<start>..<end>`

Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
(inclusive).

Another way of specifying a version range is using the star-symbol: `*`

Using `*` refers to "all available versions" in the space or branch and is only
applicable in the cases in which a version range may be provided.

<br>
Samples:
  - `main:42` points to version 42 of the "main"-branch
  - `myTag` points to the version of the tag with ID "myTag"
  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
  - `42` points to version 42 of the "main"-branch
  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
  - `HEAD` points to the latest version of the "main"-branch
  - `myBranch` points to the latest version of the branch with ID "myBranch"
  - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
  - `0..HEAD` also points to all available versions of the "main"-branch
  - `*` also points to all versions (short form)
  - `myBranch:*` also points to all versions of branch "myBranch" (short form)
  - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
  - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch
    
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

## Manage Connectors
<details><summary><code>client.manage_connectors.<a href="src/fern/manage_connectors/client.py#L34-L66">get_connectors</a>(...) -> typing.List[ConnectorConfig]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the connectors, which the current authenticated user has access to.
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

client.manage_connectors.get_connectors()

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

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Only query selected resources by id.
    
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

<details><summary><code>client.manage_connectors.<a href="src/fern/manage_connectors/client.py#L68-L179">post_connector</a>(...) -> ConnectorConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new connector.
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
from fern import FernApi, StorageCapabilities, RemoteFunctionConfig, RemoteFunctionConfigType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manage_connectors.post_connector(
    id="my-custom-unique-id",
    params={
        "ecps": "myEncryptedAndVeryLongEcpsString",
        "autoIndexing": True,
        "propertySearch": True,
        "mvtSupport": True
    },
    capabilities=StorageCapabilities(
        preserialized_response_support=True,
        relocation_support=True,
        property_search=True,
        searchable_properties_configuration=True,
        clustering_types=[
            "hexbin",
            "quad",
            "quadbin"
        ],
    ),
    remote_functions={
        "eu-west-1": RemoteFunctionConfig(
            type=RemoteFunctionConfigType.AWS_LAMBDA,
            id="test1",
        )
    },
    contact_emails=[
        "MY_TEAM_E-MAIL@here.com",
        "DEVELOPER_E-MAIL@here.com"
    ],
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

**request:** `ConnectorConfig` 
    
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

<details><summary><code>client.manage_connectors.<a href="src/fern/manage_connectors/client.py#L181-L212">get_connector</a>(...) -> ConnectorConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the connector definition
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

client.manage_connectors.get_connector(
    connector_id="connectorId",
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

**connector_id:** `str` — The unique identifier of the connector.
    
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

<details><summary><code>client.manage_connectors.<a href="src/fern/manage_connectors/client.py#L214-L245">delete_connector</a>(...) -> ConnectorConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a connector configuration.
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

client.manage_connectors.delete_connector(
    connector_id="connectorId",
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

**connector_id:** `str` — The unique identifier of the connector.
    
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

<details><summary><code>client.manage_connectors.<a href="src/fern/manage_connectors/client.py#L247-L364">patch_connector</a>(...) -> ConnectorConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a connector.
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
from fern import FernApi, StorageCapabilities, RemoteFunctionConfig, RemoteFunctionConfigType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manage_connectors.patch_connector(
    connector_id="connectorId",
    id="my-custom-unique-id",
    params={
        "ecps": "myEncryptedAndVeryLongEcpsString",
        "autoIndexing": True,
        "propertySearch": True,
        "mvtSupport": True
    },
    capabilities=StorageCapabilities(
        preserialized_response_support=True,
        relocation_support=True,
        property_search=True,
        searchable_properties_configuration=True,
        clustering_types=[
            "hexbin",
            "quad",
            "quadbin"
        ],
    ),
    remote_functions={
        "eu-west-1": RemoteFunctionConfig(
            type=RemoteFunctionConfigType.AWS_LAMBDA,
            id="test1",
        )
    },
    contact_emails=[
        "MY_TEAM_E-MAIL@here.com",
        "DEVELOPER_E-MAIL@here.com"
    ],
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

**connector_id:** `str` — The unique identifier of the connector.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConnectorConfig` 
    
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

## Manage Subscriptions
<details><summary><code>client.manage_subscriptions.<a href="src/fern/manage_subscriptions/client.py#L32-L63">get_subscriptions</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of all subscription for a space.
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

client.manage_subscriptions.get_subscriptions(
    space_id="spaceId",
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

**space_id:** `str` — The unique identifier of the space.
    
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

<details><summary><code>client.manage_subscriptions.<a href="src/fern/manage_subscriptions/client.py#L65-L135">post_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a subscription.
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
from fern import FernApi, SubscriptionConfig, SubscriptionConfigType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manage_subscriptions.post_subscription(
    space_id="spaceId",
    id="my-subscription-id",
    destination="string",
    config=SubscriptionConfig(
        type=SubscriptionConfigType.PER_FEATURE,
    ),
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Subscription` 
    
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

<details><summary><code>client.manage_subscriptions.<a href="src/fern/manage_subscriptions/client.py#L137-L172">get_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the subscription definition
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

client.manage_subscriptions.get_subscription(
    space_id="spaceId",
    subscription_id="subscriptionId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**subscription_id:** `str` — The unique identifier of the subscription.
    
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

<details><summary><code>client.manage_subscriptions.<a href="src/fern/manage_subscriptions/client.py#L174-L250">put_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or replaces a subscription to a space.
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
from fern import FernApi, SubscriptionConfig, SubscriptionConfigType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manage_subscriptions.put_subscription(
    space_id="spaceId",
    subscription_id="subscriptionId",
    id="my-subscription-id",
    destination="string",
    config=SubscriptionConfig(
        type=SubscriptionConfigType.PER_FEATURE,
    ),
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**subscription_id:** `str` — The unique identifier of the subscription.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Subscription` 
    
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

<details><summary><code>client.manage_subscriptions.<a href="src/fern/manage_subscriptions/client.py#L252-L287">delete_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a subscription configuration.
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

client.manage_subscriptions.delete_subscription(
    space_id="spaceId",
    subscription_id="subscriptionId",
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

**space_id:** `str` — The unique identifier of the space.
    
</dd>
</dl>

<dl>
<dd>

**subscription_id:** `str` — The unique identifier of the subscription.
    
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

## ManageDataReferences
<details><summary><code>client.manage_data_references.<a href="src/fern/manage_data_references/client.py#L29-L100">query_data_references</a>(...) -> typing.List[DataReference]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queries for Data References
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

client.manage_data_references.query_data_references(
    entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
    start_version=123,
    end_version=456,
    source_system="IML",
    target_system="S3",
    content_type="application/geo+json-seq",
    object_type="features",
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

**entity_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**only_stale:** `typing.Optional[bool]` — If set to true, only stale Data References are returned. Default is false.
    
</dd>
</dl>

<dl>
<dd>

**start_version:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**end_version:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**source_system:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**target_system:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**content_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**object_type:** `typing.Optional[str]` 
    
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

<details><summary><code>client.manage_data_references.<a href="src/fern/manage_data_references/client.py#L102-L191">create_data_reference</a>(...) -> DataReference</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Data Reference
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

client.manage_data_references.create_data_reference(
    entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
    is_patch=True,
    end_version=134,
    object_type="features",
    content_type="application/geo+json-seq",
    location="s3://bucket/prefix/to/files",
    source_system="IML",
    target_system="S3",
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

**request:** `DataReference` 
    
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

<details><summary><code>client.manage_data_references.<a href="src/fern/manage_data_references/client.py#L193-L224">get_data_reference</a>(...) -> DataReference</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a single Data Reference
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

client.manage_data_references.get_data_reference(
    reference_id="referenceId",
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

**reference_id:** `str` — The unique identifier of the Data Reference.
    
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

<details><summary><code>client.manage_data_references.<a href="src/fern/manage_data_references/client.py#L226-L256">delete_data_reference</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a single Data Reference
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

client.manage_data_references.delete_data_reference(
    reference_id="referenceId",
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

**reference_id:** `str` — The unique identifier of the Data Reference.
    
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

