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

Requirements:
- Should be compatible with python 3.14
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- It should be able to check that my code raises an exception

Criteria:
- The tool should be able to compare floats with some tolerance (calculating distances HU1)
- When a test fails, the message should show the expected value and the obtained value

Tested assertion tool :
- assert : https://docs.python.org/3.14/reference/simple_stmts.html#the-assert-statement
- unittest : https://docs.python.org/3.14/library/unittest.html
- assertpy : https://pypi.org/project/assertpy/

Testing method

I will create a file for each tool, outside the repository, in a python 3.14 environment created with uv. Each file will be launched with `python <file>.py`, without any runner.

Each file contains the same tests:
- Detects that my code raises a ValueError
- Compares a float with tolerance (based on the HU1)
- Shows the expected and obtained values when a test fails

Tests




## Framework and test-runner

The test runner and the cli tools and Framework are the same tool in my choices. Which is almost always the case in python

Requirements
- Should be compatible with python 3.14
- It should still be maintained (one year max)
- The tool should be mature (no less than one year)
- Can group the tests
- Can be configured to not write its cache in the project directory
Criteria
- The time of execution of the same test should be faster
- The compatibility with the choosen tools


List of tests runners
- pytest : https://docs.pytest.org/en/stable/
- nose2 : https://docs.nose2.io/en/latest/
- unittest : https://docs.python.org/3/library/unittest.html


Testing method

I will be using the environment created with uv, then for the three runners I will measure the time it takes to performs all the assertation tests, for that I will use hyperfine
- I will check if the cache can be disabled, or moved
- I will test that the runner can use the files created for the assertion
- I will run theses test several times and mesure it 
