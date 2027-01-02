# Objective 5 - Choosing a base image

## Requirements
- Supports Python 3.14 or later and for the images without Python, uv will install a version of this range
- Is maintained (updated during the last year at least)

## Criteria
- Compressed size of the final image: the image will be downloaded every time the integration service uses it. I measure the compressed size because it is the same on all machines.
- Performance: I will measure the time to launch the tests with the given command, because it will be used every time.

To find the best image, I will first consider the execution time, because every time I launch the command, I will have to wait for this time. Then I will consider the size of the image, because it could already be downloaded, so it matters less.

## Search (20.12.2026)

- `ghcr.io/astral-sh/uv:debian-slim`: https://docs.astral.sh/uv/guides/integration/docker/#getting-started
- `ghcr.io/astral-sh/uv:alpine`: https://docs.astral.sh/uv/guides/integration/docker/#getting-started
- `python:latest`: https://hub.docker.com/_/python
- `python:3-slim`: https://hub.docker.com/_/python
- `python:alpine`: https://hub.docker.com/_/python
- `debian:stable-slim`: https://hub.docker.com/_/debian
- `ubuntu:latest`: https://hub.docker.com/_/ubuntu
- `alpine:latest`: https://hub.docker.com/_/alpine

## Testing method
1. Create the complete Dockerfile, containing the base image, uv and Python.
2. Measure the size of the final image.
3. Measure the performance of the image, meaning I will launch the given command and measure the time it takes.

### Script:
I'm measuring the time with hyperfine. I used the same command for the 8 images.

```bash
hyperfine --warmup 3 --runs 20 \
  "docker run -u 1001 -t -v `pwd`:/app/test test-python-latest"
```
[Tested Dockerfiles](https://github.com/Gom01/IV_Cursos_deportes/tree/e38bd01/Dockerfiles)

## Results (20.12.2026)

I have the mean wall time ± standard deviation and compressed size for each images.
For all of them, the Python version in the final image is 3.15.3.
- `python:latest`: 1.508 s ± 0.111, 439 MB
- `debian:stable-slim`: 1.645 s ± 0.154, 83.5 MB
- `ubuntu:latest`: 1.665 s ± 0.197, 95.7 MB
- `python:3-slim`: 1.678 s ± 0.097, 63.9 MB
- `ghcr.io/astral-sh/uv:debian-slim`: 1.807 s ± 0.110, 84.1 MB
- `python:alpine`: 2.026 s ± 0.295, 39.3 MB
- `alpine:latest`: 2.198 s ± 0.148, 50.7 MB
- `ghcr.io/astral-sh/uv:alpine`: 2.455 s ± 0.213, 51.5 MB

![hyperfine](../img/container.png)
![size](../img/size.png)

## Choice
Based on the results, we can see that `python:latest`, `debian:stable-slim`, `ubuntu:latest` and `python:3-slim` have almost the same time (around 1.6s). A small difference like this (0.17s at most) means that the images are equivalent.
I don't consider the others because the difference is bigger (at least 0.3s).
In this group, `python:3-slim` is the smallest image (63.9 MB), so I choose it.

## Rebuilding the image

The image is rebuilt when the workflow, the `Dockerfile`, `pyproject.toml` or `uv.lock` is modified, because these files are used to build it.
When my code, tests or documentation change, I don't need to rebuild the image, because the project folder is mounted directly in the container, in `/app/test`.
`Objetivo-5` is there to publish the image before merging into `main`.
