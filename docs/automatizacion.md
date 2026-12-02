# Choosing a dependency manager and a task manager

## 1. Goal

For my project I need to find a task manager and a dependency manager (Python 3.14).


## 2. The dependency manager

### 2.1 Requirements

The tools I need should follow the Python standards and the best practices, because it's the language I'm using for my project. As the course guide says: "If there is a standard, you first have to know it; then you simply have to follow it and adapt the rest of the criteria to it."

- The Python standard for describing a project is the `pyproject.toml` file.
- Dependencies go in `[project]` (PEP 621) and development dependencies in `[dependency-groups]` (PEP 735).
	- https://packaging.python.org/en/latest/flow/
	- https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

All the tools that I will use are reproducible, because they all use a lock file (`uv.lock`, `pdm.lock`, `poetry.lock`, `pylock.toml`).


### 2.2 Criteria

The two criteria that I will measure are the installation time of the tool and the installation time of the project.

These are the most important criteria for my project. According to the course guide, these tools will be used in objectives 5 and 6 (containers and continuous integration), where "installation and execution speed is essential". In those cases, everything is often reinstalled every time.

Also, my code has no dependencies. That is why what matters most is the time to install the tool.


### 2.3 Tools studied

I took the list from the official Python guide: https://packaging.python.org/en/latest/tutorials/managing-dependencies/#other-tools-for-application-dependency-management

- Poetry: https://python-poetry.org/docs/
- PDM: https://pdm-project.org/en/latest/
- uv: https://docs.astral.sh/uv/
- Hatch: https://hatch.pypa.io/

### 2.4 Test scenario

I use Hyperfine for my tests, because it repeats the measurements and computes statistics on the results (mean and standard deviation). It allows me to be more precise in my tests.

For each tool, I measure two times:

1. the time to install the tool, with the command given on its official website:
	- uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
	- Poetry: `curl -sSL https://install.python-poetry.org | python3 -`
	- PDM: `curl -sSL https://pdm-project.org/install.sh | bash`
	- Hatch: `curl -sSfL https://github.com/pypa/hatch/releases/latest/download/hatch-x86_64-unknown-linux-gnu.tar.gz | tar -xz -C ~/.local/bin && hatch --version`
2. the time to install the project:
	- a. create the virtual environment (`.venv`)
	- b. read the dependencies in `pyproject.toml`
	- c. resolve the versions and write the lockfile (`uv.lock`, `pdm.lock`, `poetry.lock`, `pylock.toml`)
	- d. download and install the packages.

So that the 4 tools do the same work, I told them not to install the project as a package, because it is not one.


Conditions:
- same computer, same network, all 4 tools on the same day
- WSL (Ubuntu 26.04.1) with Python 3.14.4, because CI and containers will run on Linux
- I will use hyperfine v2.0.0
- each measurement is reapeated 10 times
- each tool starts from a copy of the project with the same `pyproject.toml`
- Before each tries I delete the tool, cache, .venv and lock files.

#### Script

```bash
## Installation of the tool
hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache <tool_files>' '<install_command>'
## Installation of the project
hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache .venv <lockfile>' '<project_command>'
```

For example, I use it like this with uv:

`hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache ~/.local/bin/uv' 'curl -LsSf https://astral.sh/uv/install.sh | sh'`

`hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache .venv uv.lock' 'uv sync'`

### 2.5 Results

Measurements from 02 December 2026.

- uv 0.13.12: installation of the tool 4.970 s ± 0.523 s, installation of the project 1.684 s ± 0.377 s
- PDM (version): installation of the tool 36.441 s ± 2.230 s, installation of the project 11.346 s ± 0.730 s
- Poetry (version): installation of the tool 47.377 s ± 6.550 s, installation of the project 10.769 s ± 1.286 s
- Hatch (version): installation of the tool ... s ± ... s, installation of the project ... s ± ... s

Screenshots of the measurements:

#### 2.5.1 uv
![uv](../img/uv.png)

#### 2.5.2 PDM
![PDM](../img/pdm.png)

#### 2.5.3 Poetry
![poetry](../img/poetry.png)

#### 2.5.4 Hatch
![Hatch](../img/hatch.png)


### 2.6 Choice

...

## 3. The task manager

The task manager should follow the standards and best practices of Python. The PEP 518 explains that tools should put their configuration in the `[tool]` table of the `pyproject.toml` (https://packaging.python.org/en/latest/specifications/pyproject-toml/). That is why I will only analyse the tools which use the `pyproject.toml` file.

### 3.1 Requirements

- The task manager should work with uv. So it must be installed with `uv add --dev` and run with `uv run`, because I chose uv in part 2.
- Precise commands: I can launch only one task, without running the others.
- I want my task manager to be stable and still updatedand (last version less than one year)
- I will only use a tool which can put its tasks inside the `pyproject.toml`.

### 3.2 Criteria

To compare these tools, I will measure:
- The installation time of the task manager.
- The execution time of a task, so I can find which one is the fastest. The task is run much more often than the installation, both by me and in CI.

### 3.3 Tools studied

- Poe the Poet: https://poethepoet.natn.io/
- pyproject-runner: https://pypi.org/project/pyproject-runner/

List of task tools for uv: https://github.com/astral-sh/uv/issues/5903

### 3.4 Test scenario

For each tool, I measure it's installation time, then I measure the time it takes to launch a task.

Test 1
- I start from a clean copy of the project.
- Installation of the project with `uv sync` (not measured).
- The other tool is uninstalled before the measurement.
- Measurement of the installation time of the tool, 20 times. Before each run, the tool is uninstalled and the cache is emptied.

Test 2
- Installation of the two tools with `uv add --dev <package_name>` (not measured).
- Adding a task `test = "pytest"` in the `pyproject.toml`.
- Launching the task 20 times and measuring it, after 3 warm-up runs.

Conditions:
- same computer, same network, all tools on the same day;
- Hyperfine version 2.0.0 for the benchmarking;
- WSL (Ubuntu 26.04.1) with Python 3.14.4;
- the project has one minimal test.

#### Script

```bash
## Measuring the installation of the tool
hyperfine --runs 20 --prepare 'uv remove --dev <package_name>; uv cache clean' 'uv add --dev <package_name>'
## Measuring the task
hyperfine --warmup 3 --runs 20 'uv run --no-sync poe test' 'uv run --no-sync rr test'
```

For each tool, I launch both commands.

### 3.5 Results

Measurements from 2 December 2026 with Hyperfine (mean ± standard deviation, 20 runs).

- Poe the Poet (0.49.0): installation 1.915 s ± 0.467 s, task execution 0.690 s ± 0.058 s
- pyproject-runner (0.3.1): installation 1.146 s ± 0.081 s, task execution 0.661 s ± 0.071 s

Screenshots of the measurements:

#### 3.5.1 Poe the Poet
![Poe](../img/poe.png)

#### 3.5.2 pyproject-runner
![Pyproject-runner](../img/pyproject-runner.png)

#### 3.5.3 tests
![test](../img/test.png)

### 3.6 Choice
My choice is pyproject-runner, because its installation is clearly faster than Poe the Poet (1.146s). For the execution of tasks, both tools are almost the same: pyproject-runner is a bit faster on average, but the difference is too small to be significant.