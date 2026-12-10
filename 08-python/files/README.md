# Sara's tools

Small Python tools for the coffee shop servers.

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Use
    ./healthcheck.py servers.yaml
    ./logreport.py /var/log/coffee/access.log

## Test
    pytest
