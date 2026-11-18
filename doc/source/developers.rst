.. SPDX-License-Identifier: GPL-3.0-or-later

For developers
==============

Testing cqfd
------------

The codebase contains tests that can be invoked using the following command,
if the :doc:`requirements <requirements>` are met on the system:

::

	$ make tests

Documentation
-------------

Build the documentation using *make(1)*:

::

	$ make doc
	make -C doc html
	Running Sphinx v7.2.6
	(...)
	build succeeded.

	The HTML pages are in build/html.

Manual pages
------------

Build the manual pages using *make(1)*:

::

	$ make man
	asciidoctor -b manpage -o cqfd.1 cqfd.1.adoc
	gzip -c cqfd.1 >cqfd.1.gz
	asciidoctor -b manpage -o Cqfdfile.5 Cqfdfile.5.adoc
	gzip -c Cqfdfile.5 >Cqfdfile.5.gz
	rm cqfd.1 Cqfdfile.5
