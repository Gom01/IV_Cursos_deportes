# Objective 5 - Choosing a base image

Related to issue #48

In Objective 5, I need to find a base image to create a reproducible testing environment for my project.

## What the project uses
- Python (language)
- uv (dependency and tool manager)

## Ways of creating the image
I saw different ways to create images in my specific case. 
- Use a Python image and install uv
- Use a uv image and install Python
- Use a minimal Linux image and install uv and Python

## Requirements
- Supports the latest Python version (3.15.3). For the images without Python, uv will install it directly.
- Is maintained (updated during the last year at least)

## Criteria
- Compressed size of the final image: the image will be downloaded every time the integration service uses it. I measure the compressed size because it is the same on all machines. If I measured the download time, it would not be the same, because it depends on the network.
- Performance: I will measure the time to launch the tests with the given command, because it will be used every time.

To find the best image, I will first consider the execution time, because every time I launch the command, I will have to wait for this time. Then I will consider the size of the image, because it could already be downloaded, so it matters less.

## Search (20.12.2026)

### uv images

Source: https://docs.astral.sh/uv/guides/integration/docker/#getting-started

- `ghcr.io/astral-sh/uv:debian-slim`
- `ghcr.io/astral-sh/uv:alpine`

### Python images

Sources:
- https://hub.docker.com/_/python
- https://devguide.python.org/versions/

Images:
- `python:latest`
- `python:3-slim`
- `python:alpine`

### Minimal Linux images

Sources:
- https://hub.docker.com/_/debian
- https://www.debian.org/releases/
- https://hub.docker.com/_/ubuntu
- https://ubuntu.com/about/release-cycle
- https://hub.docker.com/_/alpine
- https://alpinelinux.org/releases/

Images:
- `debian:stable-slim`
- `ubuntu:latest`
- `alpine:latest`

### Selection of the image

To choose these images, I checked that they meet all the requirements. The image must have an OS with a shell, so that I can install Python and run the tests.
I only kept stable images. Also, they are Docker Official Images or images made by the uv maintainers.
I also only kept images with a tag that always gives the latest version (for example `python:3-slim` or `alpine:latest`).

Other source: https://devopscycle.com/blog/how-do-you-choose-a-docker-base-image/

## Dockerfile

Example of the Dockerfile with the latest Alpine image:

```dockerfile
FROM alpine:latest

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

RUN adduser -D -H unprivileged

ENV UV_PROJECT_ENVIRONMENT=/app/.venv
ENV UV_PYTHON_INSTALL_DIR=/app/python
ENV PYTHONPATH=/app/test/src
ENV UV_NO_CACHE=1

COPY --chown=unprivileged pyproject.toml uv.lock /app/
USER unprivileged

RUN uv sync --locked --no-install-project --project /app/

WORKDIR /app/test
ENTRYPOINT ["uv", "run", "--no-sync", "rr", "test"]
```

## Testing

For each image I chose, I will:
1. Create the complete Dockerfile, containing the base image, uv and Python.
2. Measure the size of the final image.
3. Measure the performance of the image, meaning I will launch the command and measure the time it takes. ```docker run -u 1001 -t -v `pwd`:/app/test [nick-estudiante]/[nombre-del-repo]```

### Script:
I'm measuring the time with hyperfine.
```bash
hyperfine --warmup 3 --runs 20 \
  "docker run -u 1001 -t -v `pwd`:/app/test test-python-latest"
```
[Tested Dockerfiles](https://github.com/Gom01/IV_Cursos_deportes/tree/e38bd01/Dockerfiles)

## Results (20.12.2026)

On the server, the time will be a bit different, but the groups will stay the same, because I used the same conditions.

Mean wall time ± standard deviation, compressed size, and last update of the base image
For all of them, the Python version in the final image is 3.15.3.
- `python:latest`: 1.508 s ± 0.111, 439 MB, 19.12.2026
- `debian:stable-slim`: 1.645 s ± 0.154, 83.5 MB, 18.12.2026
- `ubuntu:latest`: 1.665 s ± 0.197, 95.7 MB, 03.12.2026
- `python:3-slim`: 1.678 s ± 0.097, 63.9 MB, 19.12.2026
- `ghcr.io/astral-sh/uv:debian-slim`: 1.807 s ± 0.110, 84.1 MB, 17.12.2026
- `python:alpine`: 2.026 s ± 0.295, 39.3 MB, 16.12.2026
- `alpine:latest`: 2.198 s ± 0.148, 50.7 MB, 16.12.2026
- `ghcr.io/astral-sh/uv:alpine`: 2.455 s ± 0.213, 51.5 MB, 17.12.2026


![hyperfine](../img/container.png)
![size](../img/size.png)

## Conclusion
Based on the results, we can see that the glibc-based images have almost the same execution time, around 1.6 s, because their standard deviations overlap. So they are the fastest group. In this group, I will look for the image with the smallest size. For the size, we see that `python:3-slim` (63.9 MB) is lighter than the other images of this group.

We notice that a smaller size does not mean a faster execution: for example, `python:alpine` is the smallest image (39.3 MB), but it takes more time (2.026 s, compared to 1.678 s for `python:3-slim`). I don't consider `python:latest` because its size (439 MB) is bigger than the others of the group. Based on all that, I will choose the image `python:3-slim`.

## Rebuilding the image

The image is rebuilt when the workflow, the `Dockerfile`, `pyproject.toml` or `uv.lock` is modified, because these files are used inside the image or used to make it.
It is also rebuilt every week on Monday at 3:00 UTC using a cron, because the base image could change sometimes, so I need to take the latest version of it.
When my code, tests or documentation change, I don't need to rebuild the image, because the project folder is mounted directly in the container, in `/app/test`.
`Objetivo-5` is there to publish the image before merging into `main`.
