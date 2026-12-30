# Choosing the CI system

In this objective I want to use CI systems to automate my tests.
For that I will use two different tools:
- One tool launches the Docker image, which contains the latest stable version of Python (`python:3-slim`)
- The other tool launches `uv run rr test` with the oldest version which works with my project (3.14). Because when I use python 3.13 I get a NameError with PosicionLV95. I also test the version in development (3.16), so I will always be notified if something breaks.

## Requirements
- I want to use only free tools (using the free plans)
- It should be compatible with GitHub, be able to start my tests on push, and return the results via the Checks API.
- One of the systems should be able to use the container that I have on Docker Hub.

## Criteria
- Time before getting the results: I will measure the time from the `git push` to the final result on GitHub. It contains the waiting time of the service, the startup of the machine, the download or installation of dependencies, the tests and finally the results in GitHub. This is important because this is what the developer will have to wait for when working.

## Services (22.12.2026)
I used this list of integration tools: https://dev.to/dev_tips/50-best-cicd-tools-for-2025-the-ultimate-guide-to-automating-your-devops-pipeline-eh1

This list contains 50 tools, but I only tried GitHub Actions, CircleCI, Buildkite and Semaphore. I didn't keep Semaphore because it only sends commit statuses and doesn't use the Checks API. For the others, some were not free or needed a credit card (Travis CI, Google Cloud Build), some only send commit statuses (AppVeyor). Other tools had to be installed on my own server (Jenkins, TeamCity, Buildbot...). Some were only for deployment (Spinnaker, ArgoCD...), and finally some couldn't be used with my GitHub repository (Bitbucket Pipelines).

The tools I selected:
- GitHub Actions: https://github.com/features/actions
- CircleCI: https://circleci.com/
- BuildKite: https://buildkite.com/docs/pipelines/configure/notify

## How I will test it
For the tests I will push 10 times on my branch, and measure the time it takes for each CI system. I will use the time between the `git push`, noted with the command `date`, and the `completed_at` of the check in GitHub. Between each attempt, I will wait until everything is finished.

For each tool I created one configuration file. At each push, each tool will:
- launch the tests with Python 3.14
- launch the tests with Python 3.16
- launch the Docker container

These three tasks run in parallel, and all the tools start on the same push, and Buildkite was measured later.

I will then calculate the mean and the standard deviation for each tool and each role. For the Python role, I will take the slowest of 3.14 and 3.16. For the container role, I will take the Docker container alone. For each role, I will choose the fastest tool, and I need two different tools in the end.
I added two rules after the measurements:
- If the means are too close to decide only with the speed, I also look at which tool is the most regular (the smallest standard deviation). This matters because the developer then knows how long he will have to wait.
- If a tool is already used for one role, I cannot use it for the other one.

## Script and example
For this we cannot use hyperfine, so I decided to measure by hand my results.

First, I noted the start time and pushed an empty commit:
```bash
git commit --allow-empty -m "refs #52 Taking the measurements <id>" && date -u && git push
```

When everything was finished, I read the end time (`completed_at`) of each check on GitHub:
```bash
gh api repos/Gom01/IV_Cursos_deportes/commits/558cd2a/check-runs --jq '.check_runs[] | .name, .completed_at'
```

Time = `completed_at` - time of the push.

![Results of one test](../img/github_ci.png)
![Time of the push](../img/push.png)

## Results (22.12.2026 and 30.12.2026)
Time in seconds from the `git push` to the `completed_at` of the check, for the 10 pushes. I tested Buildkite later, beacuse I thought that it only sent commit statuses.

### 22.12.2026
Testing Python (slowest of the two versions):
- GitHub Actions: 21, 14, 20, 15, 17, 16, 16, 20, 22, 15
Mean: 17.6 s, standard deviation: 2.9 s
- CircleCI: 36, 14, 22, 39, 14, 19, 15, 15, 18, 14
Mean: 20.6 s, standard deviation: 9.3 s

Testing the container:
- GitHub Actions: 31, 16, 18, 22, 18, 18, 19, 15, 28, 20
Mean: 20.5 s, standard deviation: 5.2 s
- CircleCI: 37, 13, 22, 40, 17, 23, 15, 17, 18, 13
Mean: 21.5 s, standard deviation: 9.6 s

The 10 pushes are the commits from [558cd2a](https://github.com/Gom01/IV_Cursos_deportes/commit/558cd2abe0624081a9e780b639b5307958e5c7a5) to [503ab7e](https://github.com/Gom01/IV_Cursos_deportes/commit/503ab7e9def252372abe5495476314cf31a00556).

### 30.12.2026
On these pushes, GitHub Actions only launched the Python tests and CircleCI only the container.

Testing Python (slowest of the two versions):
- Buildkite: 21, 19, 19, 18, 19, 18, 19, 19, 19, 17
Mean: 18.8 s, standard deviation: 1.0 s
- GitHub Actions: 14, 19, 17, 12, 20, 13, 13, 13, 15, 14
Mean: 15.0 s, standard deviation: 2.7 s

Testing the container:
- Buildkite: 19, 19, 19, 18, 18, 22, 18, 18, 19, 17
Mean: 18.7 s, standard deviation: 1.3 s
- CircleCI: 27, 21, 24, 40, 18, 18, 47, 41, 20, 48
Mean: 30.4 s, standard deviation: 12.2 s

The 10 pushes are the commits from [565c8d5](https://github.com/Gom01/IV_Cursos_deportes/commit/565c8d5) to [18d050f](https://github.com/Gom01/IV_Cursos_deportes/commit/18d050f).

## Choice
For the Python tests, I choose GitHub Actions because it is the fastest. On the same pushes, its mean is 15.0 s against 18.8 s for Buildkite, and the standard deviations don't overlap. It is also faster and more regular than CircleCI (standard deviation of 2.9 s against 9.3 s).

For the container, I cannot choose GitHub Actions because it is already used for the Python tests, and I need two different tools. Based on my tests, Buildkite is faster than CircleCI (18.7 s against 30.4 s) and much more regular, so I choose Buildkite.