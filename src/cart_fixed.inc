; This cartridge's own routines in the fixed slice: what must run while another
; slice than the game's is in the window.
;
;   CaKernel  the coins and the six bars
;   FarStr    half a line of words from another slice. ARCANON's

COINS   = 48                    ; lines of the screen the coins fly in
BAR     = 8                     ; lines in a bar, and 4 between two
SAY_COL = $2E                   ; the words' colour

; 128 lines: 2 to set up, 48 of coins, 2 black, 6 bars of 12, 2 black, and 2 to
; give the kit its sprites back. The setting up and the giving back are ARCANON's.
        SUBROUTINE
CaKernel
        sta WSYNC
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

        ldx #5                  ; the top bar first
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

        sta WSYNC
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
        lda #SAY_COL            ; 5
        sta COLUP0              ; 8
        sta COLUP1              ; 11
        jsr Return              ; 23
        nop                     ; 25
        sta HMCLR               ; 28
        jmp HiTail

BarOne  .byte 0, $0F, $0F, $0F
BarTwo  .byte 0, $3F, $7F, $FF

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
