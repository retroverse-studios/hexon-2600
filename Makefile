# HEXON for the Atari 2600. `make` builds the cartridge.
DASM_INC := $(shell dirname $$(dirname $$(readlink -f $$(which dasm))))/machines/atari2600
ROM := build/hexon.bin

$(ROM): src/hexon.asm tools/coins.py
	@mkdir -p build
	python3 tools/coins.py build/coins.inc
	dasm src/hexon.asm -Ibuild -I$(DASM_INC) -f3 -v0 -o$@ -lbuild/hexon.lst -sbuild/hexon.sym
	@size=$$(wc -c < $@); if [ $$size -ne 4096 ]; then echo "FAIL: ROM is $$size bytes, not 4096"; exit 1; fi

test: $(ROM)
	python3 tests/test_fair.py

# the copy people play
download: $(ROM)
	cp $(ROM) downloads/hexon.bin

clean:
	rm -rf build

.PHONY: test download clean
