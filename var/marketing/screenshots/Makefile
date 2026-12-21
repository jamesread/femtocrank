# Regenerates FemtoCrank marketing screenshots. FemtoCrank is a static CSS
# theme, so the "stack" is a throwaway static file server on a non-default
# port, serving the committed demo pages (index.html, tests/*.html), which
# only contain fictional data. The server is always stopped afterwards.

ROOT := $(abspath ../../..)
TMP := tmp

PORT := 18510

.PHONY: all up shoot manifest down clean

all:
	@$(MAKE) up shoot manifest; rc=$$?; $(MAKE) down; exit $$rc

up:
	mkdir -p $(TMP)
	{ python3 -m http.server $(PORT) --bind 127.0.0.1 --directory $(ROOT) > $(TMP)/http.log 2>&1 & echo $$! > $(TMP)/http.pid; }
	@for i in $$(seq 30); do curl -fsS http://127.0.0.1:$(PORT)/index.html >/dev/null 2>&1 && exit 0; sleep 0.5; done; \
		echo "Static server did not start; see $(TMP)/http.log"; exit 1

shoot:
	repo-helper screenshot --config screenshots.ini

manifest:
	./generate-manifest.py

down:
	-@[ -f $(TMP)/http.pid ] && kill $$(cat $(TMP)/http.pid) 2>/dev/null; true
	-@rm -f $(TMP)/http.pid

# Removes only the files this pipeline creates, never a recursive delete.
clean: down
	rm -f $(TMP)/http.log
	-rmdir $(TMP)
