# HEXON for the Atari 2600. `make` builds the cartridge; `make test` checks it.
# The framework is the lab kit, copied into kit/: see kit/KIT.md.
DASM_INC := $(shell dirname $$(dirname $$(readlink -f $$(which dasm))))/machines/atari2600
KIT := kit
ROM := build/hexon.bin
GEN := build/gen
SRC := $(wildcard src/*.asm src/*.inc $(KIT)/src/*.inc)

all: $(ROM)

$(GEN)/font.inc: tools/font.py $(KIT)/tools/make_font.py
	@mkdir -p $(GEN)
	python3 tools/font.py $@
$(GEN)/figures.inc: tools/data.py tools/words.py tools/coins.py tools/font.py tools/art.py tools/scenes.py tools/qr.py $(wildcard words/*.txt)
	@mkdir -p $(GEN)
	python3 tools/words.py
	python3 tools/data.py $(GEN)

$(GEN)/how_pic.inc: tools/how.py tools/font.py words/how.txt
	@mkdir -p $(GEN)
	python3 tools/how.py $@

$(ROM): $(SRC) $(GEN)/font.inc $(GEN)/figures.inc $(GEN)/how_pic.inc
	dasm src/main.asm -Isrc -I$(KIT)/src -I$(GEN) -I$(DASM_INC) -f3 -v0 -o$@ -lbuild/hexon.lst -sbuild/hexon.sym
	@size=$$(wc -c < $@); if [ $$size -ne 131072 ]; then echo "FAIL: ROM is $$size bytes, not 131072"; exit 1; fi

test: $(ROM)
	python3 $(KIT)/tools/vendor.py --check .
	python3 tests/test_fair.py
	python3 tests/test_words.py
	python3 tests/test_game.py
	python3 tests/test_how.py
	python3 tests/test_ink.py

# The web page's copies of the cartridge, its words and pictures, and its document
# pages. Needs Pillow, Node, pandoc, Chrome and the studio's landing-kit beside this folder.
site: $(ROM)
	cp $(ROM) downloads/hexon.bin
	cp $(ROM) site/hexon.bin
	python3 tools/web_data.py site/report/data.js
	python3 tools/site_art.py
	node tests/test_report.mjs
	node ../landing-kit/pages.mjs
	node ../landing-kit/pages.mjs check

clean:
	rm -rf build

.PHONY: all test site clean
.DELETE_ON_ERROR:
