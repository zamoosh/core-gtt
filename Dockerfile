FROM python:3.13.3-slim

ENV MODULE_NAME=core.asgi
ENV VARIABLE_NAME=application
ENV DJANGO_SETTINGS_MODULE=core.settings
ENV WORKINGDIR=/app

WORKDIR $WORKINGDIR

COPY --link ./requirements.txt /app/requirements.txt
RUN --mount=type=cache,target=/root/.cache/pip pip install --upgrade -r /app/requirements.txt

COPY --link . /app
