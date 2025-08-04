FROM python:3.9

WORKDIR /app

RUN mkdir /app/bin
COPY ./bin/clustalw2 ./bin/
COPY ./bin/clustalw_help ./bin/

RUN mkdir -p /data


