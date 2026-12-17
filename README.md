err-devops-borat
================

*This is a plugin for [errbot](https://errbot.io/)
to display random quotes from dev humour Twitter accounts.*


Installation
------------

### Using Errbot's `!repos install`

Execute `!repos install errbotio/err-devops-borat`.

Dependencies can be installed using `pip install -r requirements.txt` on the command line
or automatically by the bot by setting `AUTOINSTALL_DEPS = True` in your `config.py`.

### Using `pip` (entry point package)

```bash
pip install git+https://github.com/errbotio/err-devops-borat.git
```

Errbot will automatically discover the plugin via the `errbot.plugins` entry point.


Usage
-----

Execute `!help DevOpsBorat` to get an overview of available commands.

### Examples

```text
!borat
!jesus
!yoda
```


Testing & Development
---------------------

Requires Python 3.12 or newer.

1. Create a virtual environment and install the plugin with development dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install ".[dev]"
   ```

2. Run the test suite:

   ```bash
   pytest -v
   ```

3. Run linting, import sorting, and formatting checks (or install the git pre-commit hook):

   ```bash
   ruff check .
   ruff format --check .
   ```

   To run checks automatically before every commit:

   ```bash
   pre-commit install
   pre-commit run --all-files
   ```


Credits
-------

Vincent Alsteen (https://github.com/valsteen)
