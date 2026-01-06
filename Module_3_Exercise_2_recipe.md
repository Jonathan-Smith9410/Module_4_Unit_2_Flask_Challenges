
# {{ NAME }} Route Design Recipe

_Copy this design recipe template to test-drive a plain-text Flask route._

## 1. Design the Route Signature

_Include the HTTP method, the path, and any query or body parameters._


POST /sort_names
    names: a string of comma separated names


## 2. Create Examples as Tests

_Go through each route and write down one or more example responses._

_Remember to try out different parameter values._

_Include the status code and the response body._

```python


# POST http://localhost:5001/sort-names
#     names=Joe,Alice,Zoe,Julia,Kieran
# Expected response (200 OK):
"""
Alice,Joe,Julia,Kieran,Zoe
"""

# POST http://localhost:5001/sort-names
#     with no names
# Expected response (400 Bad Request):
"""
Please provide a list of names
"""
```

## 3. Test-drive the Route

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
For test driving see /tests/test_app.py
```

