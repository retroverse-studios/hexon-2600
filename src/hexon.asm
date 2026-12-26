; HEXON for the Atari 2600, a first screen: throw three coins, six times, and
; watch a figure of six lines build, and change.
;
; Hold fire to shake the coins, and let go to throw them. Heads count 3 and
; tails 2. 7 is a solid line and 8 a broken one. 9 and 6 are too, and are about
; to change into the other. After the sixth, fire changes them, and then starts
; again. RESET starts again at any time.
;
; No words yet. A plain 4K cartridge.

        processor 6502
        include "vcs.h"

COINS   = 60                    ; lines of the screen the coins fly in
BAR     = 13                    ; lines in a bar,
GAP     = 5                     ; and under it

S_WAIT  = 0                     ; the coins lie there
S_SHAKE = 1                     ; fire is held
S_THROW = 2                     ; they are in the air
S_COUNT = 3                     ; all are down
S_DONE  = 4                     ; six lines
S_TURN  = 5                     ; the lines that change are changing
S_AFTER = 6                     ; the second figure

        seg.u vars
        org $80
rnd     ds 4                    ; 32 bits, never 0
state   ds 1
clock   ds 1                    ; frames since the state began
frame   ds 1
count   ds 1                    ; lines so far
lines   ds 6                    ; 6 to 9, the bottom one first. 0 is not thrown yet
style   ds 6                    ; what each bar looks like: 0 none, 1 broken, 2 closing, 3 solid
tint    ds 6                    ; and its colour
ground  ds 6                    ; and what is behind it
faces   ds 3                    ; how each coin landed: 0 heads, 1 tails
high    ds 3                    ; how far up each is, 0 to 32
show    ds 3                    ; which picture of it, 0 to 4
ptr     ds 12
held    ds 1                    ; fire, last frame
loud    ds 1                    ; the sound, dying away
keep    ds 1
third   ds 1
ends    ds 0

        seg code
        org $F000

        SUBROUTINE
Start   sei
        cld
        ldx #0
        txa
.clear  sta 0,x
        inx
        bne .clear
        dex
        txs
        lda #$5A                ; any start but 0. When fire is pressed decides the rest
        sta rnd
        lda #$C3
        sta rnd+2
        lda #65                 ; three close copies of each sprite, side by side: 48 dots
        ldx #0
        jsr Place
        lda #73
        ldx #1
        jsr Place
        sta WSYNC
        sta HMOVE
        lda #3
        sta NUSIZ0
        sta NUSIZ1
        sta VDELP0
        sta VDELP1
        lda #1
        sta CTRLPF              ; the right half of the figure mirrors the left
        jsr Again

        SUBROUTINE
Frame   lda #2
        sta VBLANK
        sta VSYNC
        sta WSYNC
        sta WSYNC
        sta WSYNC
        lda #0
        sta VSYNC
        lda #43
        sta TIM64T
        jsr Coins
        jsr Bars
.wait   lda INTIM
        bne .wait
        sta WSYNC

; ------------------------------------------------------------------ the picture
        sta WSYNC
        sta VBLANK              ; A is 0
        lda #$2A
        sta COLUP0
        sta COLUP1
        ldx #7
.top    sta WSYNC
        dex
        bne .top
        ldy #COINS-1
        sty keep
        lda (ptr),y
        sta GRP0
        sta WSYNC
        bit keep                ; the first line begins where the others do
.coin   lda (ptr+2),y
        sta GRP1
        lda (ptr+4),y
        sta GRP0
        lda (ptr+6),y
        sta third
        lda (ptr+8),y
        tax
        lda (ptr+10),y
        ldy third
        sty GRP1
        stx GRP0
        sta GRP1
        sta GRP0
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
        sta GRP1
        ldx #6
.under  sta WSYNC
        dex
        bne .under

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
        ldy #GAP-3
.below  sta WSYNC
        dey
        bne .below
        dex
        bpl .bar
        sta WSYNC
        lda #0
        sta COLUBK
        ldx #7
.foot   sta WSYNC
        dex
        bne .foot

        lda #2
        sta VBLANK
        ldx #3                  ; whole lines, because a timer that ends near the end of
.rest   sta WSYNC               ; a line is sometimes a line late
        dex
        bne .rest
        lda #35
        sta TIM64T
        inc frame               ; the game's thinking is done under the picture,
        inc clock               ; and the drawing up over it
        bne .go
        dec clock               ; it stops at 255
.go     jsr Stir
        jsr Sound
        lda SWCHB
        lsr
        bcs .play
        jsr Again
.play   jsr Play
.over   lda INTIM
        bne .over
        sta WSYNC
        jmp Frame

BarOne  .byte 0, $0F, $0F, $0F
BarTwo  .byte 0, $3F, $7F, $FF

; ------------------------------------------------------------------ the game
        SUBROUTINE
Again   ldx #11                 ; no lines
        lda #0
.none   sta lines,x             ; and no bars: style follows lines
        dex
        bpl .none
        ldx #5
.dark   sta ground,x
        dex
        bpl .dark
        sta count
        lda #S_WAIT
; falls through
Go      sta state               ; begin state A
        lda #0
        sta clock
        rts

        SUBROUTINE
Play    lda INPT4               ; held: bit 7 is fire now, bit 6 is fire last time
        eor #$80
        and #$80
        lsr held
        ora held
        and #$C0
        sta held
        ldx state
        lda PlayHi,x
        pha
        lda PlayLo,x
        pha
        rts
PlayLo  .byte <(Wait-1), <(Shake-1), <(Throw-1), <(Count-1), <(Done-1), <(Turn-1), <(After-1)
PlayHi  .byte >(Wait-1), >(Shake-1), >(Throw-1), >(Count-1), >(Done-1), >(Turn-1), >(After-1)

        SUBROUTINE
Wait    lda held
        bpl .r
        cmp #$80                ; down now, and not before,
        beq .yes
        lda count               ; or, between throws, already down
        beq .r
.yes
        lda #S_SHAKE
        jmp Go
.r      rts

        SUBROUTINE
Shake   lda clock
        and #7
        bne .quiet
        lda #6                  ; a rattle
        ldx #8
        ldy #9
        jsr Noise
.quiet  bit held
        bmi .r
        lda rnd                 ; let go. Each coin takes a bit of its own
        sta keep
        ldx #2
.flip   lda #0
        lsr keep
        rol
        sta faces,x
        dex
        bpl .flip
        lda #S_THROW
        jmp Go
.r      rts

        SUBROUTINE
Throw   ldx #2                  ; each coin comes down with a noise of its own
.each   lda clock
        cmp Lands,x
        bne .next
        stx keep
        lda #10
        ldy Chime,x
        ldx #4
        jsr Noise
        ldx keep
.next   dex
        bpl .each
        lda clock
        cmp #74
        bcc .r
        lda #S_COUNT
        jmp Go
.r      rts
Lands   .byte 34, 44, 54        ; the frame each coin is down
Chime   .byte 9, 7, 8

        SUBROUTINE
Count   lda clock
        cmp #1
        bne .r
        lda #9                  ; three heads are 9, and each tail takes one away
        sec
        sbc faces
        sec
        sbc faces+1
        sec
        sbc faces+2
        ldx count
        sta lines,x
        lsr                     ; odd is solid
        lda #1
        bcc .broken
        lda #3
.broken sta style,x
        inc count
        ldy Notes,x
        lda #12
        ldx #12
        jsr Noise
        rts
.r      cmp #24
        bcc .no
        lda #S_WAIT
        ldx count
        cpx #6
        bcc .more
        jsr Paint
        lda #S_DONE
.more   jmp Go
.no     rts
Notes   .byte 29, 26, 23, 19, 17, 14

        SUBROUTINE
Done    lda clock
        cmp #40                 ; time to look at it
        bcc .r
        lda held
        cmp #$80
        bne .r
        ldx #5
.any    lda lines,x
        cmp #6
        beq .turn
        cmp #9
        beq .turn
        dex
        bpl .any
        jmp Again               ; nothing changes
.turn   lda #S_TURN
        jmp Go
.r      rts

        SUBROUTINE
Turn    lda clock               ; solid opens and broken closes, by way of halfway
        cmp #20
        beq .half
        cmp #40
        beq .whole
        cmp #60
        bcc .r
        jsr Paint
        lda #S_AFTER
        jmp Go
.half   lda #2
        ldy #0
        .byte $2C               ; skip the next two bytes
.whole  ldy #1
        ldx #5
.line   lda lines,x
        cmp #6
        beq .six
        cmp #9
        bne .same
        lda #1                  ; 9 becomes 8, broken
        bne .set
.six    lda #3                  ; 6 becomes 7, solid
.set    cpy #0
        bne .to
        lda #2
.to     sta style,x
        cpy #0
        beq .same
        cmp #3
        lda #8
        bcc .now
        lda #7
.now    sta lines,x
.same   dex
        bpl .line
        lda #8
        ldx #12
        ldy #11
        jmp Noise
.r      rts

        SUBROUTINE
After   lda clock
        cmp #40
        bcc .r
        lda held
        cmp #$80
        bne .r
        jmp Again
.r      rts

; Behind the figure: the upper three lines choose a sky and the lower three a ground.
        SUBROUTINE
Paint   ldx #0
        jsr .half
        ldx #3
.half   lda #0
        sta keep
        lda lines+2,x           ; odd is solid. The bottom line is the lowest bit
        lsr
        rol keep
        lda lines+1,x
        lsr
        rol keep
        lda lines,x
        lsr
        rol keep
        lda keep
        asl
        adc keep                ; three colours each. Carry is clear
        tay
        lda Land,y
        sta ground,x
        lda Land+1,y
        sta ground+1,x
        lda Land+2,y
        sta ground+2,x
        rts
Land    .byte $F0, $F2, $22     ; earth
        .byte $60, $62, $64     ; thunder
        .byte $90, $92, $A2     ; water
        .byte $A2, $A4, $B4     ; lake
        .byte $00, $04, $06     ; mountain
        .byte $40, $42, $34     ; fire
        .byte $C0, $C2, $C4     ; wind
        .byte $80, $82, $84     ; heaven

; ------------------------------------------------------------------ what is seen
        SUBROUTINE
Coins   ldx #2
.each   lda state
        cmp #S_SHAKE
        beq .shake
        cmp #S_THROW
        beq .fly
        ldy #0
        lda faces,x
        bpl .put                ; always
.shake  jsr Spin
        lda frame               ; they jump about in the hand
        lsr
        clc
        adc Later,x
        and #3
        tay
        jmp .shown
.fly    lda clock
        cmp Lands,x
        bcs .landed
        adc Late,x              ; each path is the same one, begun at a different time
        lsr
        tay
        lda Path,y
        tay
        jsr Spin
        jmp .shown
.landed ldy #0
        lda faces,x
.put    sta show,x
.shown  sty high,x
        dex
        bpl .each

        ldx #2                  ; six pointers, two for each coin
.point  ldy Four,x
        lda show,x
        asl
        sta keep
        stx third
        ldx keep
        lda CoinLo,x
        clc
        adc #32
        sta ptr,y
        lda CoinHi,x
        sta ptr+1,y
        lda CoinLo+1,x
        clc
        adc #32
        sta ptr+2,y
        lda CoinHi+1,x
        sta ptr+3,y
        ldx third
        lda ptr,y
        sec
        sbc high,x
        sta ptr,y
        lda ptr+2,y
        sec
        sbc high,x
        sta ptr+2,y
        dex
        bpl .point
        rts
Four    .byte 0, 4, 8
Later   .byte 0, 2, 5
Late    .byte 20, 10, 0
Path    .byte 6, 11, 15, 19, 22, 25, 27, 29, 30, 31, 32, 32, 32, 31, 30, 29, 27, 25, 22, 19, 15, 11, 6, 3, 0, 2, 3, 0

        SUBROUTINE
Spin    lda frame               ; the picture of a turning coin. Y is kept
        lsr
        clc
        adc Later,x
        and #7
        sty keep
        tay
        lda Turning,y
        ldy keep
        sta show,x
        rts
Turning .byte 0, 2, 3, 4, 1, 2, 3, 4

        SUBROUTINE
Bars    ldx #5
.each   lda #$1C
        ldy state
        cpy #S_COUNT
        bne .not
        ldy clock               ; the newest line is bright at first
        cpy #12
        bcs .not
        inx
        cpx count
        beq .new
        dex
        jmp .not
.new    dex
        lda #$0E
.not    ldy state
        cpy #S_DONE
        beq .may
        cpy #S_TURN
        bne .set
.may    ldy lines,x             ; those about to change glow
        cpy #6
        beq .glow
        cpy #9
        bne .set
.glow   lda frame
        lsr
        lsr
        and #7
        tay
        lda Glow,y
.set    sta tint,x
        dex
        bpl .each
        rts
Glow    .byte $1C, $1E, $0E, $0E, $0E, $1E, $1C, $1A

; ------------------------------------------------------------------ small things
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

        SUBROUTINE
Stir    ldy #11                 ; eleven steps of a 32-bit shift register, ARCANON's
.step   lsr rnd+3
        ror rnd+2
        ror rnd+1
        ror rnd
        bcc .no
        lda rnd+3
        eor #$80
        sta rnd+3
        lda rnd+2
        eor #$20
        sta rnd+2
        lda rnd
        eor #$03
        sta rnd
.no     dey
        bne .step
        rts

        SUBROUTINE
Place   sta WSYNC               ; sprite X at dot A, nearly
        sec
.div    sbc #15
        bcs .div
        eor #7
        asl
        asl
        asl
        asl
        sta RESP0,x
        sta HMP0,x
        rts

        include "coins.inc"

        echo "bytes free:", [$FFFA - *]d
        org $FFFA
        .word Start, Start, Start
