# Reference
## Users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L58-L184">list_users</a>(...) -> ListUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all users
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_users()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListUsersRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListUsersRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L186-L234">create_user</a>(...) -> CreateUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a user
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
from fern import FernApi, UserAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.users.create_user(
    type="type",
    attributes=UserAttributes(),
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

**request:** `User` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L236-L285">get_user</a>(...) -> GetUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetUserRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L287-L313">delete_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a user by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.delete_user(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L315-L370">update_user</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update user information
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
from fern import FernApi, UserAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_user(
    id_="id",
    type="type",
    attributes=UserAttributes(),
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `User` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L372-L405">authenticate_user</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticate user using email and password

*master_access_token* will be set and it will be used for authorization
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.authenticate_user(
    email="email",
    password="password",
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L407-L456">get_user_role</a>(...) -> Role</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get user's role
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user_role(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetUserRoleRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L458-L591">list_user_reviews</a>(...) -> ListUserReviewsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all reviews related to this user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_user_reviews(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListUserReviewsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListUserReviewsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L593-L726">list_user_media</a>(...) -> ListUserMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all media related to this user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_user_media(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListUserMediaRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListUserMediaRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L728-L861">list_user_orders</a>(...) -> ListUserOrdersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all orders related to this user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_user_orders(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListUserOrdersRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListUserOrdersRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L863-L996">list_user_payments</a>(...) -> ListUserPaymentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all payments related to this user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.list_user_payments(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListUserPaymentsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListUserPaymentsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L998-L1041">get_current_user</a>(...) -> GetCurrentUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get current user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_current_user()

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

**fields:** `typing.Optional[GetCurrentUserRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1043-L1092">get_supplier_user</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the user related to this supplier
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_supplier_user(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetSupplierUserRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1094-L1143">get_order_owner</a>(...) -> GetOrderOwnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about order owner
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_order_owner(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetOrderOwnerRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1145-L1194">get_payment_owner</a>(...) -> GetPaymentOwnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the owner of the payment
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
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_payment_owner(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetPaymentOwnerRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

## Suppliers
<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L46-L172">list_suppliers</a>(...) -> ListSuppliersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all suppliers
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.list_suppliers()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListSuppliersRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListSuppliersRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L174-L224">create_supplier</a>(...) -> CreateSupplierResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a supplier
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
from fern import FernApi, SupplierAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.create_supplier(
    type="type",
    attributes=SupplierAttributes(),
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

**request:** `Supplier` 
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L226-L275">get_supplier</a>(...) -> GetSupplierResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single supplier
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.get_supplier(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetSupplierRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L277-L303">delete_supplier</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a supplier by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.delete_supplier(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L305-L360">update_supplier</a>(...) -> Supplier</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update supplier information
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
from fern import FernApi, SupplierAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.update_supplier(
    id_="id",
    type="type",
    attributes=SupplierAttributes(),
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Supplier` 
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L362-L495">list_supplier_products</a>(...) -> ListSupplierProductsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all products related to this supplier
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.list_supplier_products(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListSupplierProductsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListSupplierProductsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L497-L630">list_supplier_sales</a>(...) -> ListSupplierSalesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all sales related to this supplier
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.list_supplier_sales(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListSupplierSalesRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListSupplierSalesRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.suppliers.<a href="src/fern/suppliers/client.py#L632-L765">list_supplier_reviews</a>(...) -> ListSupplierReviewsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all reviews made to this supplier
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
    environment=FernApiEnvironment.DEFAULT,
)

client.suppliers.list_supplier_reviews(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListSupplierReviewsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListSupplierReviewsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

## Products
<details><summary><code>client.products.<a href="src/fern/products/client.py#L47-L173">list_products</a>(...) -> ListProductsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all products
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.list_products()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListProductsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListProductsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L175-L223">create_product</a>(...) -> CreateProductResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a product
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
from fern import FernApi, ProductAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.products.create_product(
    type="type",
    attributes=ProductAttributes(),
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

**request:** `Product` 
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L225-L274">get_product</a>(...) -> GetProductResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single product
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetProductRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L276-L302">delete_product</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete product by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.delete_product(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L304-L355">update_product</a>(...) -> Product</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update product information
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
from fern import FernApi, ProductAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.products.update_product(
    id_="id",
    type="type",
    attributes=ProductAttributes(),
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Product` 
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L357-L490">list_product_reviews</a>(...) -> ListProductReviewsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all reviews related to this product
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.list_product_reviews(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListProductReviewsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListProductReviewsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L492-L541">get_product_supplier</a>(...) -> Supplier</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the supplier of the product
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product_supplier(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetProductSupplierRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L543-L592">get_product_cetegory</a>(...) -> GetProductCetegoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the category of this prodcut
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.get_product_cetegory(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetProductCetegoryRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.products.<a href="src/fern/products/client.py#L594-L716">list_order_products</a>(...) -> ListOrderProductsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List collection of products in an order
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
    environment=FernApiEnvironment.DEFAULT,
)

client.products.list_order_products(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListOrderProductsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListOrderProductsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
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

## Media
<details><summary><code>client.media.<a href="src/fern/media/client.py#L37-L163">list_media</a>(...) -> ListMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all media resources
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
    environment=FernApiEnvironment.DEFAULT,
)

client.media.list_media()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListMediaRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListMediaRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L165-L197">create_medium</a>(...) -> CreateMediumResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a medium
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
    environment=FernApiEnvironment.DEFAULT,
)

client.media.create_medium(
    media=["example_media"],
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

**media:** `typing.Optional[typing.List[core.File]]` — Array of media files to be uploaded with maximum file size 100MB and maximum 10 files per request
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L199-L248">get_medium</a>(...) -> GetMediumResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single media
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
    environment=FernApiEnvironment.DEFAULT,
)

client.media.get_medium(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetMediumRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L250-L276">delete_medium</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete *Media* Resource by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.media.delete_medium(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L278-L327">get_medium_user</a>(...) -> GetMediumUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about the owner of this medium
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
    environment=FernApiEnvironment.DEFAULT,
)

client.media.get_medium_user(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetMediumUserRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

## Reviews
<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L42-L168">list_reviews</a>(...) -> ListReviewsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all reviews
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.list_reviews()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListReviewsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListReviewsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L170-L198">create_review</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Review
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.create_review()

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

**data:** `typing.Optional[Review]` 
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L200-L249">get_review</a>(...) -> GetReviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single review.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.get_review(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetReviewRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L251-L277">delete_review</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete Review by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.delete_review(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L279-L333">update_review</a>(...) -> Product</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update review information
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
from fern import FernApi, ReviewAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.update_review(
    id_="id",
    type="type",
    attributes=ReviewAttributes(
        content="content",
        rate=1.1,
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Review` 
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L335-L384">get_review_owner</a>(...) -> GetReviewOwnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about the reviewer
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.get_review_owner(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetReviewOwnerRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.reviews.<a href="src/fern/reviews/client.py#L386-L435">get_review_product</a>(...) -> GetReviewProductResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about the review product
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
    environment=FernApiEnvironment.DEFAULT,
)

client.reviews.get_review_product(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetReviewProductRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

## Categories
<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L42-L168">list_categories</a>(...) -> ListCategoriesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all categories resources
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
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.list_categories()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListCategoriesRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListCategoriesRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L170-L220">create_category</a>(...) -> CreateCategoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new Category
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
from fern import FernApi, CategoryAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.create_category(
    type="type",
    attributes=CategoryAttributes(
        name="name",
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

**request:** `Category` 
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L222-L271">get_cetegory</a>(...) -> GetCetegoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single category.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.get_cetegory(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetCetegoryRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L273-L299">delete_cetegory</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a cetegory by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.delete_cetegory(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L301-L354">update_cetegory</a>(...) -> Category</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update product information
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
from fern import FernApi, CategoryAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.update_cetegory(
    id_="id",
    type="type",
    attributes=CategoryAttributes(
        name="name",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Category` 
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L356-L405">get_cetegory_parent</a>(...) -> GetCetegoryParentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the parent category of a category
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
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.get_cetegory_parent(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetCetegoryParentRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.categories.<a href="src/fern/categories/client.py#L407-L540">list_category_products</a>(...) -> ListCategoryProductsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all products related to this category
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
    environment=FernApiEnvironment.DEFAULT,
)

client.categories.list_category_products(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListCategoryProductsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListCategoryProductsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

## Roles
<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L43-L169">list_roles</a>(...) -> ListRolesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all roles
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
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.list_roles()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListRolesRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListRolesRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L171-L219">create_role</a>(...) -> CreateRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a role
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
from fern import FernApi, RoleAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.create_role(
    type="type",
    attributes=RoleAttributes(),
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

**request:** `Role` 
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L221-L270">get_role</a>(...) -> GetRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single role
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
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.get_role(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetRoleRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L272-L298">delete_role</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a role by its id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.delete_role(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L300-L353">update_role</a>(...) -> Role</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update role information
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
from fern import FernApi, RoleAttributes
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.update_role(
    id_="id",
    type="type",
    attributes=RoleAttributes(),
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Role` 
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L355-L488">list_role_users</a>(...) -> ListRoleUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all users that have a the specified role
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
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.list_role_users(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListRoleUsersRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListRoleUsersRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L490-L623">list_role_permissions</a>(...) -> ListRolePermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all permissions of the specified role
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
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.list_role_permissions(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListRolePermissionsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListRolePermissionsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

## Permissions
<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L30-L156">list_permissions</a>(...) -> ListPermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all permissions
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
    environment=FernApiEnvironment.DEFAULT,
)

client.permissions.list_permissions()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListPermissionsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListPermissionsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L158-L207">get_permissions</a>(...) -> Permission</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single user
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
    environment=FernApiEnvironment.DEFAULT,
)

client.permissions.get_permissions(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetPermissionsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

## Orders
<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L36-L162">list_orders</a>(...) -> ListOrdersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List collection of orders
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.list_orders()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListOrdersRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListOrdersRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L164-L192">create_order</a>(...) -> Order</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an Order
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.create_order()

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

**data:** `typing.Optional[Order]` 
    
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

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L194-L243">get_order</a>(...) -> GetOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single order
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.get_order(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetOrderRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L245-L271">checkout_order</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a stripe payment intent for an order that will be used client side for checkout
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.checkout_order(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L273-L299">cancel_order</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel the order and refund the payment of the order if paid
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.cancel_order(
    id="id",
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

**id:** `str` — Resource unique identifier
    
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

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L301-L350">get_payment_order</a>(...) -> GetPaymentOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the order related to this payment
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
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.get_payment_order(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetPaymentOrderRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

## Payments
<details><summary><code>client.payments.<a href="src/fern/payments/client.py#L30-L156">list_payments</a>(...) -> ListPaymentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List collection of payment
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
    environment=FernApiEnvironment.DEFAULT,
)

client.payments.list_payments()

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

**page:** `typing.Optional[float]` — Page number for a paginated collection of resources
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[ListPaymentsRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Include resources that is in relationship to this resource

Specified resources types must be in **lowercase**

If an empty value provided, this parameter will be **ignored**

If an unknown relationship provided, `ValidationError` will be returned

Included resources will be embeded in a field called **included** in the body of every parent resource

**NOTE:** you can't include resources that is in relationship with the included resources
(only one level of inclusion is allowed) 
.i.e you can include the *Products* resources that is in relationship with the *User*
but you can't include the *Reviews* resources that is related to the *Products* resources.

Example:
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by one or multiable fields seprated by comma (,).

If the field name is prefixed by a minus (-) then sort order will be descending 

Specified resources types must be in **lowercase**.

Fields names must be in **snake case**

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

The sort order for each sort field will be in ascending order by default
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListPaymentsRequestFilter]` 

Filter results by specific fields values

Fields names must be in **snake case**

Specified resources types must be in **lowercase**.

If an empty value provided, the parameter will be **ignored**

If an unknown field name or resource type provided, `ValidationError` will be returned

If an ambiguous or wrong syntax provided, `ValidationError` will be returned

Syntax and usage:
-------
*field_name* **operation** "value"        

Supported operations: 
--------
| Operation | Description                                                             | Applied for               |
|-----------|-------------------------------------------------------------------------|---------------------------|
| >         | Field value is greater than "value"                                     | integer - Date            |
| >=        | Field value is greater than or equal "value"                            | integer - Date            |
| <         | Field value is less than "value"                                        | integer - Date            |
| <=        | Field value is less than or equal "value"                               | integer - Date            |
| =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
| like      | Field value is like "value"                                             | string                    |
| and       | Logical AND                                                             | NA                        |
| or        | Logical OR                                                              | NA                        |
| ()        | Group logical operators together                                        | NA                        |
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — Specify the limit of a paginated resources per page
    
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

<details><summary><code>client.payments.<a href="src/fern/payments/client.py#L158-L207">get_payment</a>(...) -> GetPaymentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details about single payment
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
    environment=FernApiEnvironment.DEFAULT,
)

client.payments.get_payment(
    id="id",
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

**id:** `str` — Resource unique identifier
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[GetPaymentRequestFields]` 

Fields to be returned in the response indexed by resource type

Resource type must be singular 

Names of the fields must be in **snake case**

If no fields specified, an **empty** *attributes* field will be returned

If an unknown field name or resource type provided, `ValidationError` will be returned

**NOTE:** It can be used in conjunction with the *inlcude* parameter
to specify the fields of the inlcuded resources.

Example: ?include=reviews&fields[users]=email&fields[reviews]=rate
    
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

