# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'cqfd6'
copyright = '2026, Gaël PORTAY'
author = 'Gaël PORTAY'
release = '6'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = []

rst_epilog = '''
.. _0b69ccba9000b9298c8f0b39416884c697b50a38: https://github.com/gportay/cqfd6/commit/0b69ccba9000b9298c8f0b39416884c697b50a38
.. _AUTHORS: https://github.com/gportay/cqfd6/blob/master/AUTHORS
.. _Dockerfile: https://docs.docker.com/reference/dockerfile/
.. _Cqfdfile: https://github.com/gportay/cqfd6/blob/master/Cqfdfile
.. _Cqfdfile(5): https://github.com/gportay/cqfd6/blob/master/Cqfdfile.5.adoc
.. _bash: https://www.gnu.org/software/bash/
.. _cqfd(1): https://github.com/gportay/cqfd6/blob/master/cqfd.1.adoc
.. _docker: https://github.com/docker/docker
.. _docker-directory: https://github.com/gportay/cqfd6/tree/master/docker
.. _make-deb.sh: https://github.com/gportay/cqfd6/blob/master/make-deb.sh
.. _make-pkg.sh: https://github.com/gportay/cqfd6/blob/master/make-pkg.sh
.. _make-rpm.sh: https://github.com/gportay/cqfd6/blob/master/make-rpm.sh
.. _multi-platform: https://docs.docker.com/build/building/multi-platform/
.. _podman: https://github.com/containers/podman
.. _samples: https://github.com/gportay/cqfd6/tree/master/samples
.. _samples-Cqfdfile: https://github.com/gportay/cqfd6/blob/master/samples/Cqfdfile
'''



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_theme_options = {
    'logo': 'cqfd6_logo.svg',
}
html_static_path = ['../cqfd6_logo.svg']
