.PHONY: all install lint lint-css lint-html tests test screenshots

all: lint test

node_modules: package.json package-lock.json
	npm ci
	@touch node_modules

install: node_modules

lint: lint-css lint-html

lint-css: node_modules
	npm run lint:css

lint-html: node_modules
	npm run lint:html

test: node_modules
	npm test

# Alias; phony because tests/ is a directory.
tests: test

# Not part of `all`: needs a browser.
screenshots:
	$(MAKE) -wC var/marketing/screenshots
