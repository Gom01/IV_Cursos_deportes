# Objective 4 - Choice of tests tools

For the objective 4 I need to find tools to tests my code, for that I will have to find the following:
- assertion tool : checks if the result matches the expected result
- test runner : the tool which launches the different tests
- cli tools for running tests : launches the test runners and can give a summary on the tests

## Sources
These links contains a list of all the tools I inspected:
- https://github.com/cleder/awesome-python-testing
- https://haselhurst.co.uk/the-best-assertion-libraries-for-your-automated-tests/

## Assertion tool

### Requirements:
- Should be compatible with python 3.14
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- It should be able to check that my code raises an exception

### Criteria:
- The tool should be able to compare floats with some tolerance (calculating distances HU1)
- When a test fails, the message should show the expected value and the obtained value
- The tool should be a part of the python standard library

### Tested assertion tool :
- assert : https://docs.python.org/3.14/reference/simple_stmts.html#the-assert-statement
- unittest : https://docs.python.org/3.14/library/unittest.html
- assertpy : https://pypi.org/project/assertpy/

### Testing method

I will create a file for each tool, outside the repository, in a python 3.14 environment created with uv. Each file will be launched with `python <file>.py`, without any runner.

Each file contains the same tests:
- Detects that my code raises a ValueError
- Compares a float with tolerance (based on the HU1)
- Shows the expected and obtained values when a test fails

This is an example of tests that I used: 
```python
def verify_distance(distance):
    if distance < 0:
        raise ValueError("The distance cannot be negative")
    return distance


def test_assertpy():
    assert_that(verify_distance).raises(ValueError).when_called_with(-5).is_equal_to("The distance cannot be negative")
    print("The ValueError and its message are checked")

    assert_that(8.7 + 1.1).is_close_to(9.8, 0.0001)
    print("Check that 8.7 + 1.1 is close to 9.8 (with tolerance 0.0001)")
    try:
        assert_that(8.7 + 1.1).is_equal_to(9.8)
    except AssertionError as error:
        print("Check without tolerance: ", error)

    print("Check that the test should fail")
    assert_that(16.0).is_equal_to(17.0)
test_assertpy()
```

### Results (tested on 09/12/2026)
- assertpy:
    - The exception and message are in one line
    - Tolerance works
    - The failure message shows the expected and obtained values
- assert:
    - Exception and message have to be written by hand
    - Tolerance works only with math.isclose
    - The failure message is empty (AssertionError)
- unittest:
    - Exception and message checked with assertRaises and assertEqual
    - Tolerance works
    - The failure message shows the expected and obtained values

![assertpy](../img/assertpy.png)
![assert](../img/assert.png)
![unittest](../img/unittest.png)

### Choice 

I choose unittest.

Based on the results, `assert` needs try/except and the math library to work correctly. To use `assertpy`, we need to add a package to the project. `unittest` respects all the criteria and comes with Python, meaning that it is always maintained. So my choice is unittest.

## Framework and test-runner

The test runner and the cli tools and Framework are the same tool in my choices. Which is almost always the case in python

### Requirements
- Should be compatible with python 3.14
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- Can group the tests
- Can be configured to not write its cache in the project directory

### Criteria
- The time of execution of the same test should be faster
- The compatibility with the choosen tools


### List of tests runners
- pytest : https://docs.pytest.org/en/stable/
- nose2 : https://docs.nose2.io/en/latest/
- unittest : https://docs.python.org/3/library/unittest.html


### Testing method

I will be using the environment created with uv, then for the three runners I will measure the time it takes to performs all the assertation tests, for that I will use hyperfine
- I will test that the runner can use the files created for the assertion
- I will check if the cache can be disabled, or moved
- I will run theses test several times and mesure it 

### Results

I tested the compatibility of the three runners with unittest, the assertion tool I chose. Each runner found and ran the 2 tests of the file, so all of them are compatible.

![compatibilty](../img/compatibilty.png)

I then tested if each runner created a cache, and if it was possible to prevent it with a parameter. pytest needs one more parameter to do the same thing as nose2 and unittest (`-p no:cacheprovider`):

```bash
uv run python -B -m unittest try_runner.py
uv run python -B -m pytest -p no:cacheprovider try_runner.py
```

With these parameters, none of the three runners writes files in the directory.

![cache](../img/cache.png)

I then measured the execution time of the tests with hyperfine (mean of 20 runs), and we see a real difference.

Results:
- unittest: 72.8 ms ± 6.4 ms
- nose2: 143.7 ms ± 18.2 ms
- pytest: 410.2 ms ± 34.6 ms

![execution_time](../img/execution_time.png)

We can see that unittest is the fastest to execute.

### Choice

Based on the results, I choose unittest because it is the fastest to execute. It also comes with Python, and it is the assertion tool I already chose. I can also say that the size of unittest is nothing because it is already in python, which is important because I won't need to download and install anything during the ci/cd.

### Real tests
Based on the Hito 1, I need to test with real data. I chose a route near my hometown, took its tramos from the swisstopo file, and measured the same route on map.geo.admin.ch to be sure that my code is working.
- map.geo.admin.ch: 173.20 m
- my code: 177.1 m

A margin of 5 m is accepted, because the measure on the map does not follow exactly the points of swisstopo.

I made a screenshot of the measure on map.geo.admin.ch.
![real data test](../img/real_test.png)

### F.I.R.S.T.
I apply the F.I.R.S.T. principles to create all my tests.

- Fast: my tests are fast to run, because, as we saw, they use unittest, which is integrated in Python. Also, I use data which is written directly in the tests, so there is no need to look into a database or something else.
- Independent: every test recreates a new network (red_senderos) before each test, so no test depends on another one.
- Repeatable: the tests can be repeated, because they only use data which is written in the tests, so they are deterministic.
- Self-validating: the assertions decide alone if a test passes or fails. With the name of the test and the assertion, we can easily see which tests don't pass, and why.
- Timely: the tests were always created before, and then I added the code after (visible in the commits).