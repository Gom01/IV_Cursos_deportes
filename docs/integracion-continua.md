# Choosing the CI system

## Requirements
- I want to use only free tools (using the free plans)
- It should be compatible with GitHub and be able to start my tests on push.
- One of the systems should be able to use the container that I have on Docker Hub.

## Criteria
- Time before getting the results: I will measure the time from the `git push` to the final result on GitHub. It contains the waiting time of the service, the startup of the machine, the download or installation of dependencies, the tests and finally the results in GitHub. This is important because this is what the developer will have to wait for when working.

## Services (22.12.2026)
I used this list of integration tools: https://dev.to/dev_tips/50-best-cicd-tools-for-2025-the-ultimate-guide-to-automating-your-devops-pipeline-eh1

The tools I selected:
- GitHub Actions: https://github.com/features/actions
- CircleCI: https://circleci.com/
- BuildKite: https://buildkite.com/docs/pipelines/configure/notify
- Semaphore: https://semaphore.io/

## How I will test it
For the tests I will push 10 times on my branch, and measure the time it takes for each CI system. I will use the time between the `git push`, noted with the command `date`, and the moment when the result appears on GitHub. Between each attempt, I will wait until everything is finished.

For each tool I created one configuration file. At each push, each tool will:
- launch the tests with Python 3.14
- launch the tests with Python 3.16
- launch the Docker container

These three tasks run in parallel, and all the tools start on the same push.

I will then calculate the mean and the standard deviation for each tool and each role. For each role, I will choose the fastest tool.

I added three rules after the measurements:
- I will use three different tools, one for each role. I choose them in this order, the container, Python 3.14 and the development version of Python.
- If the means are too close to decide only with the speed (mean ± standard deviation overlap), I choose the most regular tool (the smallest standard deviation). This matters because the developer then knows how long he will have to wait.
- If a tool is already used for one role, I cannot use it for another one.

## Script and example
For this we cannot use hyperfine, so I decided to measure by hand my results.

First, I noted the start time and pushed an empty commit:
```bash
git commit --allow-empty -m "refs #52 Taking the measurements <id>" && date -u && git push
```

When everything was finished, I read the time of each result on GitHub (the second command is for Semaphore):
```bash
gh api repos/Gom01/IV_Cursos_deportes/commits/b98b943/check-runs --jq '.check_runs[] | .name, .completed_at'
gh api repos/Gom01/IV_Cursos_deportes/commits/b98b943/statuses --jq '.[] | .context, .state, .created_at'
```

Time = time of the result - time of the push.

![Results of one test](../img/github_ci.png)
![Time of the push](../img/push.png)

## Results (31.12.2026)
Testing the container:
- GitHub Actions: 14, 17, 16, 14, 20, 15, 14, 17, 17, 17
Mean: 16.1 s, standard deviation: 1.9 s
- CircleCI: 16, 16, 15, 21, 17, 12, 12, 13, 18, 17
Mean: 15.7 s, standard deviation: 2.8 s
- Buildkite: 18, 17, 17, 17, 18, 17, 17, 17, 18, 18
Mean: 17.4 s, standard deviation: 0.5 s
- Semaphore: 15, 15, 14, 16, 15, 13, 15, 16, 15, 16
Mean: 15.0 s, standard deviation: 0.9 s

Testing Python 3.14:
- GitHub Actions: 11, 14, 10, 13, 14, 11, 13, 12, 12, 12
Mean: 12.2 s, standard deviation: 1.3 s
- CircleCI: 11, 10, 12, 15, 13, 10, 10, 10, 12, 15
Mean: 11.8 s, standard deviation: 2.0 s
- Buildkite: 18, 18, 18, 18, 18, 18, 17, 17, 18, 18
Mean: 17.8 s, standard deviation: 0.4 s
- Semaphore: 14, 13, 13, 14, 13, 12, 13, 12, 12, 15
Mean: 13.1 s, standard deviation: 1.0 s

Testing the development version of Python (3.16 for now):
- GitHub Actions: 15, 15, 12, 12, 16, 11, 11, 17, 11, 14
Mean: 13.4 s, standard deviation: 2.3 s
- CircleCI: 12, 10, 12, 16, 13, 10, 10, 11, 13, 15
Mean: 12.2 s, standard deviation: 2.1 s
- Buildkite: 18, 17, 18, 18, 19, 18, 18, 17, 18, 18
Mean: 17.9 s, standard deviation: 0.6 s
- Semaphore: 14, 13, 12, 14, 13, 12, 13, 14, 12, 14
Mean: 13.1 s, standard deviation: 0.9 s

## Choice
For the container, I choose Semaphore because it is the fastest tool (15.0s). The results of CircleCI and GitHub Actions overlap with it, but Semaphore is more regular.

For Python 3.14, I cannot use Semaphore again. CircleCI and GitHub Actions are very close (11.8 s and 12.2 s), so I choose GitHub Actions because it is more regular (standard deviation of 1.3s).

For the development version of Python, CircleCI and Buildkite are left. I choose CircleCI because it is clearly faster (12.2s).