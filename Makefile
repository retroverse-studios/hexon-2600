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
$(GEN)/figures.inc: tools/data.py tools/words.py tools/coins.py tools/font.py words/figures.txt
	@mkdir -p $(GEN)
	python3 tools/words.py
	python3 tools/data.py $(GEN)

$(ROM): $(SRC) $(GEN)/font.inc $(GEN)/figures.inc
	dasm src/main.asm -Isrc -I$(KIT)/src -I$(GEN) -I$(DASM_INC) -f3 -v0 -o$@ -lbuild/hexon.lst -sbuild/hexon.sym
	@size=$$(wc -c < $@); if [ $$size -ne 65536 ]; then echo "FAIL: ROM is $$size bytes, not 65536"; exit 1; fi

test: $(ROM)
	python3 $(KIT)/tools/vendor.py --check .
	python3 tests/test_fair.py
	python3 tests/test_words.py
	python3 tests/test_game.py

# the copies people play
download: $(ROM)
	cp $(ROM) downloads/hexon.bin
	cp $(ROM) site/hexon.bin

clean:
	rm -rf build

.PHONY: all test download clean
.DELETE_ON_ERROR:
