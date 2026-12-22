# Choosing the CI system

In this objective I want to use CI systems to automate my tests.
For that I will use two different tools:
- One tool launches the Docker image, which contains the latest stable version of Python (`python:3-slim`)
- The other tool launches `uv run rr test` with the precedent version of python (3.14) and the version in development (3.16), so I will always be notified if something breaks.

## Requirements
- I want to use only free tools (using the free plans)
- It should be compatible with GitHub, be able to start my tests on push, and return the results via the Checks API.
- One of the systems should be able to use the container that I have on Docker Hub.

## Criteria
- Time before getting the results: I will measure the time from the `git push` to the final result on GitHub. It contains the waiting time of the service, the startup of the machine, the download or installation of dependencies, the tests and finally the results in GitHub. This is important because this is what the developer will have to wait for when working.

## Services (22.12.2026)
I used this list of integration tools: https://dev.to/dev_tips/50-best-cicd-tools-for-2025-the-ultimate-guide-to-automating-your-devops-pipeline-eh1

I removed all the tools which were not usable in my case for example the tools that must be installed on a server, for deployment only, not free, or only commit statuses.

The tools I selected:
- GitHub Actions: https://github.com/features/actions
- CircleCI: https://circleci.com/
- Semaphore: https://semaphore.io/

## How I will test it
For the tests I will push 10 times on my branch, and measure the time it takes for each CI system. I will use the time between the `git push`, noted with the command `date`, and the `completed_at` of the check in GitHub. Between each attempt, I will wait until everything is finished.

For each tool I created one configuration file. At each push, each tool will:
- launch the tests with Python 3.14
- launch the tests with Python 3.16
- launch the Docker container

These three tasks run in parallel, and all the tools start on the same push.

I will then calculate the mean and the standard deviation for each tool and each role. For the Python role, I will take the slowest of 3.14 and 3.16. For the container role, I will take the Docker container alone. For each role, I will choose the fastest tool.