FROM mcr.microsoft.com/devcontainers/python:1-3.11-bookworm

USER root

WORKDIR /workspace

RUN rm -f /etc/apt/sources.list.d/yarn.list
RUN apt-get update
RUN apt-get install -y git curl build-essential sqlite3
RUN apt-get clean
RUN rm -rf /var/lib/apt/lists/*

USER vscode