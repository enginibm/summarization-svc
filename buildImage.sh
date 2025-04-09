#! /bin/bash

podman build -t localhost/genai-summarize-svc:1.0 --arch amd64 .
podman tag localhost/genai-summarize-svc:1.0 quay.io/tncibmniceteam/genai-summarize-svc:1.0


