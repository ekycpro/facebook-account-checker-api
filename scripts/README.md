# Offline API checks

Install the packages listed in `scripts/requirements-contract.txt` and run `python3 scripts/check_contract.py` from the repository root.

The check validates OpenAPI, compares response fields and service names with `product.json`, and checks the public documentation links and error notes in README.md and llms.txt. No API key or network request is needed.
