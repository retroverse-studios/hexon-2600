; This cartridge's own routines in the fixed slice: what must run while another
; slice than the game's is in the window.
;
;   CaKernel  the coins or a landscape, and the six bars
;   Dark      nothing, in the same time
;   ArtLine   a line of a landscape, from its slice to the RAM
;   FarStr    half a line of words from another slice. ARCANON's
;   QrPut, QrTurn, QrShow, Peek    the QR code's. ARCANON's
;   Noise, Sound

COINS   = 48                    ; lines of the screen the coins fly in
BAR     = 8                     ; lines in a bar, and 4 between two

; 128 lines: 2 to set up, 48 of coins, 2 black, 6 bars of 12, 2 black, and 2 to
; give the kit its sprites back. The setting up and the giving back are ARCANON's.
        SUBROUTINE
CaKernel
        lda view
        beq .coins
        jmp Scene
.coins  sta WSYNC
        lda #3                  ; 2: three copies, close together
        sta NUSIZ0              ; 5
        sta NUSIZ1              ; 8
        lda #1                  ; 10
        sta VDELP0              ; 13
        sta VDELP1              ; 16
        lda #$10                ; 18
        sta HMP0                ; 21
        asl                     ; 23
        sta HMP1                ; 26
        lda #$2A                ; 28
        sta COLUP0              ; 31
        sta.w COLUP1            ; 35
        nop                     ; 37
        sta RESP0               ; 40: dot 56 after the HMOVE
        sta RESP1               ; 43: dot 64
        lda #1                  ; the right half of the figure mirrors the left
        sta CTRLPF
        sta WSYNC
        sta HMOVE
        lda #SL_COINS
        sta $3F
        ldy #COINS-1
        sty keep
        lda (ptr),y
        sta GRP0
        sta WSYNC
        bit keep                ; the first line begins where the others do
.coin   lda (ptr+2),y           ; the four writes that end at 45, 48, 51 and 54 each
        sta GRP1                ; land while the sprite they change is not being drawn
        lda (ptr+4),y
        sta GRP0
        lda (ptr+6),y
        sta third
        lda (ptr+8),y
        tax
        lda (ptr+10),y
        ldy third
        sty GRP1                ; 45
        stx GRP0                ; 48
        sta GRP1                ; 51
        sta GRP0                ; 54
        ldy keep
        dey
        bmi .down
        sty keep
        lda (ptr),y
        sta GRP0
        sta WSYNC
        jmp .coin
.down   lda #0
        sta WSYNC
        sta GRP0
        sta GRP1
        sta GRP0
        sta WSYNC

CaBars  ldx #5                  ; the top bar first
.bar    lda ground,x
        sta WSYNC
        sta COLUBK
        ldy #2
.above  sta WSYNC
        dey
        bne .above
        lda tint,x
        sta COLUPF
        ldy style,x
        lda BarOne,y
        sta PF1
        lda BarTwo,y
        sta PF2
        ldy #BAR
.solid  sta WSYNC
        dey
        bne .solid
        sty PF1
        sty PF2
        sta WSYNC
        dex
        bpl .bar
        sta WSYNC
        lda #0
        sta COLUBK
        sta WSYNC

CaGive  sta WSYNC
        sta COLUBK              ; 3
        sta PF0                 ; 6
        sta PF1                 ; 9
        sta PF2                 ; 12
        lda #6                  ; 14: the kit's sprites again
        sta NUSIZ0              ; 17
        sta NUSIZ1              ; 20
        lda PlaceP0             ; 24
        sta HMP0                ; 27
        bit frame               ; 30
        sta RESP0               ; 33
        nop                     ; 35
        sta RESP1               ; 38
        lda PlaceP1             ; 42
        sta HMP1                ; 45
        lda #0                  ; 47
        sta VDELP0              ; 50
        sta VDELP1              ; 53
        lda #$10                ; 55
        sta CTRLPF              ; 58
        sta WSYNC
        sta HMOVE               ; 3
        jsr Return              ; 15
        jsr Return              ; 27
        sta HMCLR               ; 30
; falls through
; The two lines of words, each in a colour of its own, from ink. It is the kit's own loop, without the cursor,
; and ESPERON's. Between the two is a blank row, and the colour changes there.
        lda #RAM_PIC
        sta $3E
        ldx #2
        stx keep
        ldy #15
        sta WSYNC
.band   lda #0                  ; the row above may have ended in letters
        sta GRP0
        sta GRP1
        dey
        dec keep
        bmi .out
        ldx keep
        lda ink,x
        sta COLUP0
        sta COLUP1
        lda BandEnd,x
        sta third
        sta WSYNC
        sta WSYNC
.row    lda COL0,y              ; 4
        sta GRP0                ; 7
        lda COL2,y              ; 11
        sta GRP1                ; 14
        ldx COL8,y              ; 18
        jsr Return              ; 30
        bit third               ; 33
        lda COL4,y              ; 37
        sta GRP0                ; 40
        lda COL6,y              ; 44
        sta GRP1                ; 47
        stx GRP0                ; 50
        lda COL10,y             ; 54
        sta GRP1                ; 57
        lda #$80                ; 59
        sta HMP0                ; 62
        sta HMP1                ; 65
        sta WSYNC
        sta HMOVE               ; 3
        lda COL1,y              ; 7
        sta GRP0                ; 10
        lda COL3,y              ; 14
        sta GRP1                ; 17
        ldx COL9,y              ; 21
        nop                     ; 23
        nop                     ; 25
        lda #0                  ; 27
        sta HMP0                ; 30
        sta HMP1                ; 33
        bit third               ; 36
        lda COL5,y              ; 40
        sta GRP0                ; 43
        lda COL7,y              ; 47
        sta GRP1                ; 50
        stx GRP0                ; 53
        lda COL11,y             ; 57
        sta GRP1                ; 60
        bit third               ; 63
        nop                     ; 65
        dey                     ; 67
        cpy third               ; 70
        sta HMOVE               ; 73: late, so 0 is 8 dots left
        bne .row                ; 76, the next line's 0
        IF >.row != >*
            ECHO "the loop of the two lines of words crosses a page, at", .row
            ERR
        ENDIF
        beq .band               ; always
.out    sta WSYNC
        jmp HiEnd
BandEnd .byte 0, 6

Dark    ldx #126                ; no picture: the same 128 lines
.dark   sta WSYNC
        dex
        bne .dark
        txa                     ; CaGive wants 0
        jmp CaGive

BarOne  .byte 0, $0F, $0F, $0F
BarTwo  .byte 0, $3F, $7F, $FF

; Scene: the landscape, 48 lines, from the RAM. Every line has a colour behind and
; one in front, all 40 squares of playfield, and 8 dots of a sprite: the sky's in the
; first 24 lines, and the ground's in the others. tools/scenes.py draws them.
AT_BACK  = $F000                ; 48 bytes each, the bottom line first
AT_FRONT = $F000+48
AT_PF    = $F000+96             ; three here, and three
AT_PF2   = $F100                ; over the page
AT_DOTS  = $F100+144
AT_SIZE  = $F100+192            ; the sky's sprite's, and the ground's
AT_INK   = $F100+194
        MAC FIELD               ; the playfield of line Y, both sides: 42 cycles
        lda AT_PF,y
        sta PF0
        lda AT_PF+48,y
        sta PF1
        lda AT_PF+96,y
        sta PF2
        lda AT_PF2,y
        sta PF0
        lda AT_PF2+48,y
        sta PF1
        lda AT_PF2+96,y
        sta PF2
        ENDM
        SUBROUTINE
Scene   lda #RAM_ART
        sta $3E
        sta WSYNC
        lda AT_SIZE
        sta NUSIZ0
        lda AT_SIZE+1
        sta NUSIZ1
        lda AT_INK
        sta COLUP0
        lda AT_INK+1
        sta COLUP1              ; 28
        lda #0
        sta VDELP0
        sta VDELP1
        sta WSYNC
        sta CTRLPF              ; 3
        ldx #4                  ; 5
.ground dex
        bne .ground             ; 24
        nop
        nop
        nop
        sta RESP1               ; 33: dot 36
        ldx #4
.sky    dex
        bne .sky                ; 54
        nop
        sta RESP0               ; 59: dot 114
        ldy #47
        lda AT_BACK,y
        ldx AT_DOTS,y
.up     sta WSYNC
        sta COLUBK              ; 3
        stx GRP0                ; 6
        lda AT_FRONT,y
        sta COLUPF              ; 13
        FIELD                   ; 55: each write lands while its part is not being drawn
        dey                     ; 57
        lda AT_BACK,y           ; 61
        ldx AT_DOTS,y           ; 65
        cpy #23                 ; 67
        bne .up                 ; 70
.down   sta WSYNC
        sta COLUBK
        stx GRP1
        lda AT_FRONT,y
        sta COLUPF
        FIELD
        dey                     ; 57
        bmi .end                ; 59
        lda AT_BACK,y           ; 63
        ldx AT_DOTS,y           ; 67
        jmp .down               ; 70
.end    lda #0
        ldx #1
        sta WSYNC
        sta COLUBK
        sta PF0
        sta PF1
        sta PF2
        sta GRP0
        sta GRP1
        stx CTRLPF              ; the bars' right half mirrors the left
        sta WSYNC
        jmp CaBars

; ArtLine: the nine bytes at artp, in slice artsl, to line Y of the RAM. By way of
; ptr, so only after the picture.
        SUBROUTINE
ArtLine sty keep
        lda artsl
        sta $3F
        ldy #8
.read   lda (artp),y
        sta ptr,y
        dey
        bpl .read
        lda #RAM_ART
        sta $3E
        ldy keep
.n      SET 0
        REPEAT 5
        lda ptr+.n
        sta AT_BACK+WOFF+[.n*48],y
.n      SET .n+1
        REPEND
        REPEAT 4
        lda ptr+.n
        sta AT_PF2+WOFF+[[.n-5]*48],y
.n      SET .n+1
        REPEND
; falls through
AsBack  lda curslice
        sta $3F
        rts

; ArtHead: X and Y, the size and the ink of the sprite of half A, 0 the sky, 1 the ground.
        SUBROUTINE
ArtHead sta keep
        lda #RAM_ART
        sta $3E
        txa
        ldx keep
        sta AT_SIZE+WOFF,x
        tya
        sta AT_INK+WOFF,x
        jmp AsBack

; ---------------------------------------------------------------- the QR code
; What must run while its bank of RAM is in the window, or another slice.
;   QrPut   A to the RAM at wp, and Y        QrTurn  the dots qmask of byte X, turned over
;   QrShow  the kernel, in the RAM           Peek    A = the byte at sptr, and Y, of slice dslice
        SUBROUTINE
QrPut   ldx #RAM_QR
        stx $3E
        sta (wp),y
        jmp AsBack
QrTurn  lda #RAM_QR
        sta $3E
        lda $F000,x
        eor qmask
        sta $F000+WOFF,x
        jmp AsBack
QrShow  lda #RAM_QR
        sta $3E
        jmp $F100               ; QrKern's copy
Peek    ldx dslice
        stx $3F
        lda (sptr),y
        ldx curslice
        stx $3F
        rts

        SUBROUTINE
Noise   sta loud                ; A how loud, X what kind, Y how high
        stx AUDC0
        sty AUDF0
        rts
        SUBROUTINE
Sound   lda loud
        beq .off
        lda frame
        and #1
        bne .off
        dec loud
.off    lda loud
        sta AUDV0
        rts

; FarStr: 12 characters of the line at tptr, in slice wslice, to row trow.
; A = 0 the left half, 12 the right. A tick more than the kit's DrawStr.
        SUBROUTINE
FarStr  sta tcol
        clc
        adc tptr
        sta tptr
        bcc .n
        inc tptr+1
.n      lda #12
        sta tlen
        lda curslice
        pha
        lda wslice
        sta curslice
        sta $3F
        jsr DrawStr
        pla
        sta curslice
        sta $3F
        rts
