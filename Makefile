PREFIX ?= /usr/local
BINDIR ?= $(PREFIX)/bin
TARGET := havenfetch

.PHONY: check install uninstall

check:
	python3 -m py_compile havenfetch.py

install: check
	install -d "$(DESTDIR)$(BINDIR)"
	install -m 0755 havenfetch.py "$(DESTDIR)$(BINDIR)/$(TARGET)"

uninstall:
	rm -f "$(DESTDIR)$(BINDIR)/$(TARGET)"
