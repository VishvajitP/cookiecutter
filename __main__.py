# -*- coding: utf-8 -*-
"""Allow cookiecutter to be executable from a checkout or zip file."""
import utils.http_session
import utils.transport
import utils.session
import runpy


if __name__ == "__main__":
    runpy.run_module("cookiecutter", run_name="__main__")
