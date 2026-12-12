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

- All the tools I test are reproducible because they use a lockfile. They can also export, or use, the standard lockfile of Python, `pylock.toml` ([PEP 751](https://peps.python.org/pep-0751/)). So I can easily change my tool if needed.

### 2.2 Criteria

I will measure the installation time of the tool, and also the execution time of a command, more precisely, I will measure `<tool> run`, because I will use it very often, both by me and in CI/CD. According to the course guide, these tools will be used in objectives 5 and 6 (containers and continuous integration), where "installation and execution speed is essential". In those cases, everything is often reinstalled every time.
Also the size of the tools is an important criterion, because during the CI/CD the tool will be downloaded and then installed on an empty machine. So the lighter the tool is, the better it is. My code has no dependencies.

### 2.3 Tools studied

I took the list from the official Python guide: https://packaging.python.org/en/latest/tutorials/managing-dependencies/#other-tools-for-application-dependency-management

- Poetry: https://python-poetry.org/docs/
- PDM: https://pdm-project.org/en/latest/
- uv: https://docs.astral.sh/uv/
- Hatch: https://hatch.pypa.io/

### 2.4 Test scenario

I use Hyperfine for my tests, because it repeats the measurements and computes statistics on the results (mean and standard deviation). It allows me to be more precise in my tests.

For each tool, I measure the time to install it, with the command given on its official website and also the time to execute a command. I measure also the size of the tool:

- uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Poetry: `curl -sSL https://install.python-poetry.org | python3 -`
- PDM: `curl -sSL https://pdm-project.org/install.sh | bash`
- Hatch: `curl -sSfL https://github.com/pypa/hatch/releases/latest/download/hatch-x86_64-unknown-linux-gnu.tar.gz | tar -xz -C ~/.local/bin && hatch --version`

Conditions:
- same computer, same network
- WSL (Ubuntu 26.04.1) with Python 3.14.4, because CI and containers will run on Linux
- I use hyperfine v2.0.0
- Each measurement of the installation of the tool is repeated 10 times (default of hyperfine) and each measurement of the execution is repeated 20 times with 3 warm-up runs. There is only one measurement for the size.
- Before each installation of the tool, I need to empty the cache, because the next installation will be advantaged by it, and also uninstall the tool. I do it because in the CI/CD the container or the CI will always be new.


#### Script

```bash
## Installation of the tool
hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache <tool_files>' '<install_command>'
## Time for launching a command with the dependency manager
hyperfine --warmup 3 --runs 20 '<tool> run python -m compileall -q src'
## Measuring of the size
du -shc <tool_files>
```

For example, I use it like this with uv:

`hyperfine --shell=default --prepare 'chmod -R u+w ~/.cache; rm -rf ~/.cache ~/.local/bin/uv' 'curl -LsSf https://astral.sh/uv/install.sh | sh'`

`hyperfine --warmup 3 --runs 20 'uv run python -m compileall -q src'`

`du -shc ~/.local/bin/uv ~/.local/bin/uvx`

### 2.5 Results

Measurements from 2 to 8 December 2026 (mean ± standard deviation):

- uv 0.13.12: installation time 4.97 s ± 0.52 s, command execution time 0.122 s ± 0.021 s, size 38 MB
- PDM 2.29.8: installation time 36.44 s ± 2.23 s, command execution time 0.940 s ± 0.065 s, size 81 MB
- Poetry 2.5.2: installation time 47.38 s ± 6.55 s, command execution time 1.061 s ± 0.096 s, size 125 MB
- Hatch 1.18.2: installation time 17.06 s ± 2.56 s, command execution time 0.409 s ± 0.041 s, size 173 MB

Screenshots of the measurements:

#### 2.5.1 uv
![uv](../img/uv.png)

#### 2.5.2 PDM
![PDM](../img/pdm.png)

#### 2.5.3 Poetry
![Poetry](../img/poetry.png)

#### 2.5.4 Hatch
![Hatch](../img/hatch.png)

#### 2.5.5 Command execution time
![Command](../img/command.png)

#### 2.5.6 Size of the tool
![Size](../img/size.png)

### 2.6 Choice

Based on the tests, we can see that uv is the fastest by far, 4.97 s to install the tool. It is also the fastest to run commands (0.122 s). The size of this tool is also smaller than the others (38 MB). That is why I choose uv.

## 3. The task manager

The task manager should follow the standards and best practices of Python. The PEP 518 explains that tools should put their configuration in the `[tool]` table of the `pyproject.toml` (https://packaging.python.org/en/latest/specifications/pyproject-toml/). That is why I will only analyse the tools which use the `pyproject.toml` file.

### 3.1 Requirements

- The task manager should work with uv, because it is the choice of my part 2, it must be installed with `uv add --dev` and run with `uv run`. Meaning that I will have a fixed version of my tool in the lockfile (better for reproducibility) and it can be installed easily with the project. For this reason, I'm not considering other external tools (like make or just).
- Precise commands: I can launch only one task, without running the others.
- I want my task manager to be stable and still updatedand (last version less than one year)
- I will only use a tool which can put its tasks inside the `pyproject.toml`.

### 3.2 Criteria

To compare these tools, I will measure:
- The installation time of the task manager.
- The execution time of a task, so I can find which one is the fastest. The task is run much more often than the installation, both by me and in CI.

### 3.3 Tools studied

My research was based on these websites:
- https://learn.scientific-python.org/development/guides/tasks/
- https://cookiecutter-robust-python.readthedocs.io/en/latest/topics/12_task-automation.html
- https://github.com/astral-sh/uv/issues/5903

Most of the tools were external tools (Make, just, Task), or they had their own files (Invoke with `tasks.py`, nox with `noxfile.py`). Tox creates its own environments, and others are not stable (uvtask, uv-script, Taskipy). 
Only Poe the Poet and pyproject-runner meet all my requirements.

- Poe the Poet: https://poethepoet.natn.io/
- pyproject-runner: https://pypi.org/project/pyproject-runner/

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
- the project has one minimal test, created only for the measurements, because without any test pytest returns an error.

#### Script

```bash
## Measuring the installation of the tool
hyperfine --runs 20 --prepare 'uv remove --dev <package_name>; uv cache clean' 'uv add --dev <package_name>'
## Measuring the task
hyperfine --warmup 3 --runs 20 'uv run --no-sync poe test' 'uv run --no-sync rr test'
```

I measure the installation of each tool separately, and the task of both tools together.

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
My choice is pyproject-runner, because its installation is clearly faster than Poe the Poet (1.146 s vs 1.915 s). For the execution of tasks, both tools are almost the same: the difference is too small to be significant.