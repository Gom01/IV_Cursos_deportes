# Choosing a dependency manager and a task manager

## 1. Goal

For my project I need to find a task manager and a dependency manager (Python 3.14).


## 2. The dependency manager

### 2.1 Requirements

The tools I need should follow the Python standards, because it's the language I'm using for my project. As the course guide says: "Si hay un estándar, primero hay que conocerlo; a continuación simplemente hay que seguirlo y adaptar el resto de los criterios al mismo."

- The Python standard for describing a project is the `pyproject.toml` file.
- Dependencies go in `[project]` (PEP 621) and development dependencies in `[dependency-groups]` (PEP 735).
	- https://packaging.python.org/en/latest/flow/
	- https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

All the tools that I will use are reproducible, because they all use a lock file (`uv.lock`, `pdm.lock`, `poetry.lock`).


### 2.2 Criteria

The two criteria that I will measure are the installation time of the tool and the installation time of the project.

These are the most important criteria for my project. According to the course guide, these tools will be used in objectives 5 and 6 (containers and continuous integration), where "installation and execution speed is essential". In those cases, everything is often reinstalled every time.

Also, my code has no dependencies. That is why what matters most is the time to install the tool.


### 2.3 Tools studied

I took the list from the official Python guide: https://packaging.python.org/en/latest/tutorials/managing-dependencies/#other-tools-for-application-dependency-management

- Poetry: https://python-poetry.org/docs/
- PDM: https://pdm-project.org/en/latest/
- uv: https://docs.astral.sh/uv/

### 2.4 Test scenario

For each tool, I measure two times:

1. the time to install the tool, with the command given on its official website:
	- uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
	- Poetry: `curl -sSL https://install.python-poetry.org | python3 -`
	- PDM: `curl -sSL https://pdm-project.org/install.sh | bash`
2. the time to install the project:
	- a. create the virtual environment (`.venv`)
	- b. read the dependencies in `pyproject.toml`
	- c. resolve the versions and write the lockfile (`uv.lock`, `pdm.lock`, `poetry.lock`)
	- d. download and install the packages.

So that the 3 tools do the same work, I told them not to install the project as a package, because it is not one.


Conditions:
- same computer, same network, all 3 tools on the same day
- WSL (Ubuntu 26.04.1) with Python 3.14.4, because CI and containers will run on Linux
- each tool starts from a copy of the project with the same `pyproject.toml`
- 5 attempts per measurement, I keep the average
- After each tries I delete the tool, cache, .env and lock files.
- the `time` command gives two times, and I record both: the real time (`real`) and the tool's computing time (`user`).

#### Script

```bash
#!/bin/bash

for i in 1 2 3 4 5; do
  echo "Test $i"
  chmod -R u+w ~/.cache # Poetry put read-only files
  rm -rf .venv *.lock ~/.cache ~/.local/bin/$1 ~/.local/share/$2
  echo "Installing tool"
  time bash -c "$3"
  echo "Installing project"
  time $4
done
$1 --version
```

For example, I use it like this with uv: `./mesure.sh uv uv "curl -LsSf https://astral.sh/uv/install.sh | sh" "uv sync"`

### 2.5 Results

Measurements from 30 November 2026, average of 5 attempts. Each value shows the `real` / `user` time in seconds.

- uv 0.13.10: installation of the tool 9.55 s / 0.64 s, installation of the project 4.36 s / 1.05 s
- PDM 2.29.8: installation of the tool 28.30 s / 9.38 s, installation of the project 5.35 s / 2.67 s
- Poetry 2.5.2: installation of the tool 26.71 s / 10.66 s, installation of the project 5.29 s / 1.82 s

Screenshots of the measurements:

#### 2.5.1 uv
![uv](../img/uv.png)

#### 2.5.2 PDM
![PDM](../img/pdm.png)

#### 2.5.3 Poetry
![poetry](../img/poetry.png)


### 2.6 Choice
uv is the fastest tool, for both criteria: 9.55 s / 0.64 s to install the tool and 4.36 s / 1.05 s to install the project. This is why uv will be my choice. With PDM I would only need one tool, but the problem is that it takes too much time compared to uv.

## 3. The task manager

Now I will look for a task manager.

### 3.1 Requirements

- The task manager should work with uv. So it must be installed with `uv add --dev` and run with `uv run`, because I chose uv in part 2.
- Precise commands: I can launch one task only, without running the others.
- I want my task manager to be stable and still updated (over the last year)

### 3.2 Criteria

To compare these tools, I measured
- The execution time of a task, so I can find which one is the fastest. The task is run much more often than the installation, both by me and in CI.
- The number of dependencies of a tool, the minimum is the better. Because I will have to maintain each packages.

### 3.3 Tools studied

- Poe the Poet: https://poethepoet.natn.io/
- Taskipy: https://pypi.org/project/taskipy/
- just: https://just.systems/man/en/
- Invoke: https://docs.pyinvoke.org/en/stable/

List of task tools for uv: https://github.com/astral-sh/uv/issues/5903

### 3.4 Test scenario

For each tool, I count its dependencies and I measure the time to run the `test` task (`pytest`), with the project already installed. I also measure the time of isntallation of the task manager.

1. I start from a clean copy of the project
2. I define a simple `test`
3. I install the project with `uv sync`
4. I add the tool with `uv add --dev <package_name>` and measure the time of installation
5. I count its dependencies with `uv tree --package <package_name>`
6. I measure `uv run --no-sync <command> test` 5 times.

Conditions:
- same computer, same network, all tools on the same day;
- WSL (Ubuntu 26.04.1) with Python 3.14.4;
- the project has one minimal test
- 5 attempts per tool, I keep the average;
- I record both the `real` and the `user` time.

#### Script

```bash
uv sync
echo "Time of installation of the task manager:"
time uv add --dev $1
echo "Number of dependencies: "
uv tree --package $1

for i in 1 2 3 4 5; do
  echo "test $i"
  time uv run --no-sync $2 test
done
```

I run this script once for each tool, in a clean copy of the project, with the package name and the command. For example, for Poe the Poet: `./task.sh poethepoet poe`.


### 3.5 Results

Measurements from 01 December 2026, average of 5 attempts. Each value shows the `real` / `user` time in seconds, and the number of dependencies.

- Poe the Poet 0.49.0: 0.53 s / 0.42 s, 1 dependency (pyyaml), installation 1.30 s / 0.35 s
- Taskipy 1.14.1: 0.43 s / 0.37 s, 3 dependencies (colorama, psutil, tomli), installation 2.58 s / 0.38 s
- just 1.59.0: 0.41 s / 0.34 s, 0 dependencies, installation 1.87 s / 0.35 s
- Invoke 3.0.3: 0.64 s / 0.52 s, 0 dependencies, installation 6.09 s / 0.31 s

Screenshots of the measurements:

#### 3.5.1 Poe the Poet
![Poe](../img/poe.png)

#### 3.5.2 Taskipy
![Taskipy](../img/taskipy.png)

#### 3.5.3 just
![just](../img/just.png)

#### 3.5.4 Invoke
![Invoke](../img/invoke.png)

#### 3.5.5 Task Manager Installation
![TaskManager](../img/task_manager.png)

### 3.6 Choice

Based on my criteria, I will choose just. just is the fastest tool to run the task (0.41 s / 0.34 s) and it has zero dependencies. The installation time does not separate the tools: in `user` time they are all between 0.31 s and 0.38 s, and the `real` time depends on the network.