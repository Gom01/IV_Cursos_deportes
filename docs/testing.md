# Objective 4 - Choice of tests tools

For the objective 4 I need to find tools to test my code, for that I will have to find the following:
- assertion tool : checks if the result matches the expected result
- test runner : the tool which launches the different tests
- framework : structure that helps to organise the tests

In one sentence, the framework organizes the tests, the test runner launches them, and the tests contain the assertions.

## Sources
These links contain a list of all the tools I inspected:
- https://github.com/cleder/awesome-python-testing: it classifies the Python testing tools by category (assertion libraries, test runners...)
- https://haselhurst.co.uk/the-best-assertion-libraries-for-your-automated-tests/: it is only about assertion libraries, which is the first tool I had to choose.

I found them on 09.12.2026 and completed the search for test runners on 16.12.2026. The tools I kept are the only ones which respect the requirements.

## Assertion tool

### Requirements:
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- The tool should work without runner (python <file>.py)
- It should be able to check that my code raises an exception.

### Criteria:
- The tool should be able to compare floats with some tolerance (calculating distances HU1)
- When a test fails, the message should show the expected value and the obtained value

### Tested assertion tools:
- assert : https://docs.python.org/3.14/reference/simple_stmts.html#the-assert-statement (part of Python)
- unittest : https://docs.python.org/3.14/library/unittest.html (part of Python)
- assertpy : https://pypi.org/project/assertpy/ (first version: 01.02.2015, last version: 16.11.2026)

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

Based on the results, `assert` doesn't meet the second criterion because when a test fails, the message doesn't show the expected value and the obtained value. It also needs the `math` module to compare floats with tolerance. 
`unittest` respects all the criteria and comes with Python, meaning that it is always maintained. `assertpy` respects all the criteria too.

So both `unittest` and `assertpy` meet the two criteria. However, in the next step we need to find a framework. `unittest` is a framework which already has its own assertions, but for `assertpy` I need to look for a new tool. So `assertpy` adds no value compared to `unittest`. That's why my choice is unittest.

## Framework

Based on my choice for the assertion tool, I will choose unittest as the framework, because the assertion methods (`assertEqual`, `assertRaises`...) belong to the class `TestCase`, which comes from unittest.

Source: https://docs.python.org/3/library/unittest.html

## Test-runner

### Requirements
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- Can be configured to not write its cache in the project directory
- The runner should find and execute the tests from TestCase

### Criteria
- The time of execution of the same test (shortest time)

### List of tests runners
- pytest : https://docs.pytest.org/en/stable/ (first version: 25.11.2010, last version: 27.10.2026)
- nose2 : https://docs.nose2.io/en/latest/ (first version: 19.01.2012, last version: 02.03.2026)
- unittest : https://docs.python.org/3/library/unittest.html (part of Python)
- testtools : https://pypi.org/project/testtools/ (first version: 08.04.2011, last version: 17.11.2026)
- unittest-parallel : https://pypi.org/project/unittest-parallel/ (first version: 14.02.2019, last version: 22.08.2026)
- zope.testrunner : https://pypi.org/project/zope.testrunner/ (first version: 29.04.2010, last version: 19.11.2026)

### Testing method

I will be using the environment created with uv, then for the six runners I will measure the time it takes to perform all the assertion tests, for that I will use hyperfine.

- I will run these tests several times and measure them
- I will check if the cache can be disabled, or moved

### Results (tested on 16.12.2026)

I started the measurements with the execution time of the tests with hyperfine (mean of 20 runs), and we see a real difference.

Results:
- unittest: 132.3 ms ± 23.6 ms
- nose2: 250.3 ms ± 24.2 ms
- testtools: 257.7 ms ± 42.6 ms
- zope.testrunner: 382.3 ms ± 50.7 ms
- unittest-parallel: 495.3 ms ± 61.7 ms
- pytest: 663.8 ms ± 51.5 ms

![execution_time](../img/execution_time.png)

We can see that unittest is the fastest to execute all the tests, and the difference is big. That's
why I will only test if the cache of unittest can be remove.

To prevent unittest from writing a cache in the directory, I can use this parameter:

```bash
uv run python -B -m unittest try_runner.py
```

We can see that unittest doesn't write any cache file in the directory with this parameter.

![cache](../img/cache.png)

### Choice

Based on the results, I choose unittest because it is the fastest (132.3 ms), and by far.

## F.I.R.S.T.
I apply the F.I.R.S.T. principles to create all my tests.

- Fast: my tests are fast to run, because I use data which is written directly in the tests, so there is no need to look into a database or something else.
- Independent: every test recreates a new network (red_senderos) before each test, so no test depends on another one.
- Repeatable: the tests can be repeated, because they only use data which is written in the tests, so they are deterministic.
- Self-validating: the assertions decide alone if a test passes or fails. With the name of the test and the assertion, we can easily see which tests don't pass, and why.
- Timely: the tests were always created before, and then I added the code after (visible in the commits).


## Real tests

Based on the Hito 1, I need to add a test with real data. That's why I chose a route near my hometown, took its tramos from the swisstopo file, and measured the same route on map.geo.admin.ch to be sure that my code is working.

- map.geo.admin.ch: 173.20 m
- my code: 177.1 m

A margin of 5 m is accepted, because the measure on the map does not follow exactly the points of swisstopo.

I made a screenshot of the measure on map.geo.admin.ch.
![real data test](../img/real_test.png)