#!/bin/bash

npm install -g corepack && corepack enable && corepack install

yarn install

sudo apt update && sudo apt install pandoc -y