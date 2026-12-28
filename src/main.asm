; HEXON for the Atari 2600: think of a question, throw three coins six times, and
; read the figure they make, the lines that change, and what it turns into.
;
; Built on the lab kit (kit/KIT.md): a 3E cartridge of 2K ROM slices with 1K banks
; of RAM. The game is one room, cast.inc. Its picture, the coins or a landscape and
; the bars, is drawn by a kernel of its own in the fixed slice, cart_fixed.inc, and
; the kit draws the two lines of words under it. The QR code for a phone is the
; other room, qr.inc. tools/data.py packs the words, and draws the landscapes.

        processor 6502

SLICES          = 64            ; 128K. The last is the kit's fixed slice
SL_MENU         = 0             ; room 0: the coins and the figure
SL_COINS        = 1             ; the coins' pictures
SL_SAY          = 2             ; what the screen says while they are thrown
SL_WORDS        = 3             ; to 50: the 64 figures, four to a slice, in warm, funny and serious words
SL_SKY          = 51            ; the landscapes: eight skies,
SL_GROUND       = 52            ; and eight grounds
SL_QR           = 53            ; room 1: the QR code,
SL_QRPATH       = 54            ; and where its squares are
RAM_ART         = 1             ; the RAM bank a landscape is shown from,
RAM_QR          = 2             ; and the QR code's
SL_HOW          = 55            ; room 2: how it works, on one page
ROOM_HOW        = 2
HOW_BACK        = 0             ; the title's room, where it goes back to

KIT_SCANLINES   = 1             ; a picture that does not flicker
KIT_NO_MULTIPLY = 1
KIT_NO_MULSA    = 1
KIT_NO_CELLS    = 1
KIT_NO_DOTS     = 1
KIT_NO_HELP     = 1
KIT_KEEP_SELECT = 1

        include "kit_defs.inc"

        org ROOMZP
        include "game_zp.inc"
ZPEND
        IF ZPEND > $F4
            ECHO "the variables leave under 12 bytes for the stack"
            ERR
        ENDIF

        seg code

        org SL_MENU * $800
        rorg $F000
        include "cast.inc"
        ECHO "slice 0, the game:", [$F800 - *]d, "bytes free"

        org SL_COINS * $800
        rorg $F000
        include "coins.inc"
        include "title.inc"

        org SL_SAY * $800
        rorg $F000
        include "say.inc"

        include "figures.inc"   ; this sets its own slices

        org SL_SKY * $800
        rorg $F000
        include "sky.inc"

        org SL_GROUND * $800
        rorg $F000
        include "ground.inc"

        include "qr.inc"

        org SL_QRPATH * $800
        rorg $F000
        include "qr_path.inc"

        org SL_HOW * $800
        rorg $F000
        include "how.inc"
        ECHO "slice 55, how it works:", [$F800 - *]d, "bytes free"

        SUBROUTINE              ; the kit's local labels start afresh
        include "kit_fixed.inc"
