; cast.inc: the whole game. The kit's room 0.
;
; Hold fire to shake the coins, and let go to throw them. Heads count 3 and tails 2.
; 7 is a solid line and 8 a broken one. 9 and 6 are too, and are about to change
; into the other. After the sixth, fire turns the pages of the reading: the
; two halves, the name, how things are, each line that changes, and then, when
; they have changed, the new name and what it is turning into. While they do, left
; and right change whose words they are. At the end, up sends the reading to a
; phone, which is room 1. RESET starts again at any time.
;
; A landscape is over the bars while the reading is read: a sky for the upper half and a
; ground for the lower. Two lines of it a frame come from its slice to the RAM. The
; title is one too.

ROOM    = 20                    ; how far up a coin can go

S_WAIT  = 0                     ; the coins lie there
S_SHAKE = 1                     ; fire is held
S_THROW = 2                     ; they are in the air
S_COUNT = 3                     ; all are down
S_READ  = 4                     ; six lines, and their pages
S_TURN  = 5                     ; the lines that change are changing
S_AFTER = 6                     ; the second figure, and its pages
S_TITLE = 7
S_END   = 8                     ; another question, or the phone

PG_HALF = 0                     ; the reading's pages
PG_NAME = 1
PG_NOW  = 2
PG_NONE = 3                     ; no line changes
PG_LINE = 4                     ; to 9: the six lines

        SUBROUTINE
CaInit  lda rnd                 ; the first time, the title. When fire is let go decides the rest
        bne .on
        lda #$5A
        sta rnd
        lda #$C3
        sta rnd+2
        jmp ToTitle
.on     lda #$C0                ; fire brought us here. It is not a new press
        sta held
        lda state
        cmp #S_TITLE            ; or down did, and it was the page about how it works
        beq ToTitle
        cmp #S_END
        bne Again
        lda #0                  ; back from the phone: the lines, as they were left
        sta artln
        ldx #5
.line   lda cast,x
        cmp #6
        beq .six
        cmp #9
        bne .same
        lda #8+1                ; carry is set
        sbc #1
        bne .same
.six    lda #7
.same   sta lines,x
        lsr
        lda #1
        bcc .broken
        lda #3
.broken sta style,x
        dex
        bpl .line
        jsr Paint
; falls through
End     lda #SAY_END
        jsr Tell
        lda #S_END
        bne Go                  ; always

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
        sta view
        sta artln
        sta idle
        lda #SAY_THINK
        jsr Tell
        lda #S_WAIT
; falls through
Go      sta state               ; begin state A
        lda #0
        sta clock
        rts

ToTitle lda #0
        sta view
        lda #SL_COINS
        ldx #<TitleArt
        ldy #>TitleArt
        jsr Fetch
        jsr Any
        jsr Named
        lda #S_TITLE
        bne Go                  ; always

        SUBROUTINE
CaWork  cmp #0
        bne .under
        jsr Coins               ; before the picture: what it shows
        jsr Bars
        jmp Words
.under  inc clock               ; after it: the game's thinking
        bne .go
        dec clock               ; it stops at 255
.go     jsr Stir
        jsr Sound
        lda btnNew
        lsr
        bcc .play
        jsr Again
.play   jsr Play
        jsr Art
; falls through

; Words: the next half of a line of words, if there is one to draw, and time.
        SUBROUTINE
Words   lda whalf
        beq .out
        TIME_LEFT TEXT_TICKS+6
        bcc .out
        dec whalf
        ldx whalf
        ldy #0
        cpx #2
        bcs .first
        ldy #two-one
.first  lda one,y
        sta tptr
        lda one+1,y
        sta tptr+1
        lda WordRow,x
        sta trow
        lda WordCol,x
        jmp FarStr
.out    rts
WordRow .byte 74, 74, 67, 67
WordCol .byte 12, 0, 12, 0

; Tell: put the pair of lines A of SayWords on the screen.
        SUBROUTINE
Tell    ldy #$FF
        sty told
        tax
        lda SayUp,x
        sta ink+1
        lda SayDown,x
        sta ink
        lda SayLo,x
        ldy SayHi,x
        ldx #SL_SAY
; falls through
; Put: the words at A and Y, and the 24 after them, in slice X.
Put     sta one
        sty one+1
        stx wslice
        clc
        adc #24
        sta two
        tya
        adc #0
        sta two+1
        lda #4
        sta whalf
        rts
        MAC PAIRS               ; {1} addresses 48 apart from SayWords: the low bytes, or the high
.k      SET 0
        REPEAT {1}
        .byte {2}(SayWords+.k*48)
.k      SET .k+1
        REPEND
        ENDM
        include "say_ink.inc"
SayLo   PAIRS SAYS, <
SayHi   PAIRS SAYS, >

; Voice: a figure's own words are in the voice's colour, both lines. Y is not kept.
        SUBROUTINE
Voice   ldy voice
        lda SayCol,y
        sta ink
        sta ink+1
        rts
SayCol  .byte $2E, $DE, $0E

; Tale: page A of figure fig. 0 its name, 1 now, 2 what it turns into, 3 to 8 its lines.
        SUBROUTINE
Tale    sta told
        tax
        jsr Voice
        lda fig
        and #3
        tay
        lda FigLo,y
        clc
        adc PageLo,x
        sta keep
        lda FigHi,y
        adc PageHi,x
        tay
        lda fig
        lsr
        lsr
        clc
        ldx voice               ; 16 slices each
        adc Sixteen,x
        tax
        lda keep
        jmp Put
Sixteen .byte SL_WORDS, SL_WORDS+16, SL_WORDS+32
FigLo   .byte <$F000, <($F000+432), <($F000+864), <($F000+1296)
FigHi   .byte >$F000, >($F000+432), >($F000+864), >($F000+1296)
PageLo  .byte <0, <48, <96, <144, <192, <240, <288, <336, <384
PageHi  .byte >0, >48, >96, >144, >192, >240, >288, >336, >384

        SUBROUTINE
Play    lda btn                 ; held: bit 7 is fire now, bit 6 is fire last time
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
PlayLo  .byte <(Wait-1), <(Shake-1), <(Throw-1), <(Count-1), <(Read-1), <(Turn-1), <(After-1), <(Title-1), <(Ended-1)
PlayHi  .byte >(Wait-1), >(Shake-1), >(Throw-1), >(Count-1), >(Read-1), >(Turn-1), >(After-1), >(Title-1), >(Ended-1)

        SUBROUTINE
Wait    lda held
        bpl .still
        cmp #$80                ; down now, and not before,
        beq .yes
        lda count               ; or, between throws, already down
        beq .r
.yes    lda #SAY_LETGO
        jsr Tell
        lda #S_SHAKE
        jmp Go
.still  lda count               ; before a question, for two minutes: the title, for the next person
        ora frame
        bne .r
        inc idle
        lda idle
        cmp #28
        bcc .r
        jmp ToTitle
.r      rts

; The title. Its figure changes by itself, and left and right choose the words.
        SUBROUTINE
Title   lda held
        cmp #$80
        bne .no
        jmp Again
.no     lda joyNew
        and #$20                ; down
        beq .stay
        lda #ROOM_HOW
        sta nextroom
        rts
.stay   jsr Whose
        bne .new
        lda frame               ; the upper line takes turns with how it works
        and #$7F
        bne .same
.new    jsr Named
.same   lda clock
        cmp #150
        bcc .r
        lda #0
        sta clock
Any     lda rnd                 ; any six lines
        sta keep
        ldx #5
.line   lda #1
        lsr keep
        bcc .put
        lda #3
.put    sta style,x
        sta lines,x             ; 1 and 3 are not lines, and Paint wants to know if they are solid
        dex
        bpl .line
        ldx #5                  ; 8 and 7
.eight  lda style,x
        lsr
        eor #1
        clc
        adc #7
        sta lines,x
        dex
        bpl .eight
        jmp Paint
.r      rts
Named   lda voice
        clc
        adc #SAY_WARM
        jsr Tell
        bit frame
        bpl .fire
        lda SayLo+SAY_HOW
        sta one
        lda SayHi+SAY_HOW
        sta one+1
.fire   rts

; Whose: left and right change whose words they are. Not 0 if they did.
        SUBROUTINE
Whose   lda joyNew
        and #$C0
        beq .r
        ldx voice
        asl                     ; right is carry
        bcs .right
        dex
        bpl .set
        ldx #2
        bne .set                ; always
.right  inx
        cpx #3
        bcc .set
        ldx #0
.set    stx voice
        lda #1
.r      rts

; Both: the same, while a figure is read. Its page is told again.
        SUBROUTINE
Both    jsr Whose
        beq .r
        lda told
        bmi .r
        jmp Tale
.r      rts

        SUBROUTINE
Ended   jsr Fresh
        bcc .no
        jmp Again
.no     lda joyNew
        and #$10
        beq .r
        lda #1
        sta nextroom
.r      rts

; Land: the landscape of figure fig. Fetch: the 48 lines at X and Y, in slice A.
        SUBROUTINE
LandOf  lda #0
        jsr Head
        ldx keep
        lda ArtLo,x
        ldy ArtHi,x
        tax
        lda #SL_SKY
Fetch   sta artsl
        stx artp
        sty artp+1
        lda #48
        sta artln
        rts
Head    sta third               ; half A of figure fig, 0 the sky or 1 the ground: in keep, and its sprite
        ldx fig
        ldy Halves,x
        cmp #0
        bne .low
        tya
        and #7
        bpl .got                ; always
.low    tya
        lsr
        lsr
        lsr
.got    pha
        tax
        ldy third
        beq .up
        ldy GroundInk,x
        lda GroundSize,x
        jmp .put
.up     ldy SkyInk,x
        lda SkySize,x
.put    tax
        lda third
        jsr ArtHead
        pla
        sta keep
        rts
ArtLo   .byte <$F000, <$F0D8, <$F1B0, <$F288, <$F360, <$F438, <$F510, <$F5E8
ArtHi   .byte >$F000, >$F0D8, >$F1B0, >$F288, >$F360, >$F438, >$F510, >$F5E8

; Art: two more lines of the landscape, if there are any.
        SUBROUTINE
Art     jsr .one
.one    ldy artln
        beq .r
        dey
        sty artln
        jsr ArtLine
        lda artp
        clc
        adc #9
        sta artp
        bcc .n
        inc artp+1
.n      lda artln
        beq .done
        cmp #24
        bne .r
        lda artsl
        cmp #SL_SKY
        bne .r                  ; the title goes straight on
        lda #1
        jsr Head
        ldx keep
        lda ArtLo,x
        ldy ArtHi,x
        sta artp
        sty artp+1
        lda #SL_GROUND
        sta artsl
.r      rts
.done   lda #1
        sta view
        rts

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
        sta cast,x
        lsr                     ; odd is solid
        lda #1
        bcc .broken
        lda #3
.broken sta style,x
        inc count
        ldy Notes,x
        lda lines,x
        pha
        lda #12
        ldx #12
        jsr Noise
        pla
        clc                     ; and what it was
        adc #SAY_SIX-6
        jmp Tell
.r      cmp #24
        bcc .no
        ldx count
        cpx #6
        bcc .more
        cmp #70                 ; time to read the last one
        bcc .no
        jsr Paint
        jsr LandOf
        lda #S_READ
        jsr Go
        lda #PG_HALF
        jmp Page
.more   lda #S_WAIT
        jmp Go
.no     rts
Notes   .byte 29, 26, 23, 19, 17, 14

; Fresh: carry set if fire has just gone down, and the page has been up for a while.
        SUBROUTINE
Fresh   lda clock
        cmp #20
        bcc .r
        lda held
        cmp #$80
        beq .r                  ; equal: carry is set
        clc
.r      rts

        SUBROUTINE
Read    jsr Both
        jsr Fresh
        bcc .r
        lda page
        cmp #PG_NONE
        beq .again
        cmp #PG_NOW
        bcc .next               ; from the halves to the name, and to how things are
        bne .on
        lda #PG_LINE-1          ; then the first line that changes,
.on     tax
.find   inx                     ; or the next
        cpx #PG_LINE+6
        beq .last
        lda lines-PG_LINE,x
        cmp #6
        beq .this
        cmp #9
        bne .find
.this   txa
        jmp Page
.next   adc #1                  ; carry is clear
        jmp Page
.last   lda page
        cmp #PG_NOW
        beq .none
        lda #SAY_TURN
        jsr Tell
        lda #S_TURN
        jmp Go
.none   lda #PG_NONE
        jmp Page
.again  jmp End
.r      rts

; Page: turn to page A of the first figure, with a small sound.
        SUBROUTINE
Page    sta page
        lda #0
        sta clock
        jsr Tick
        lda page
        beq .halves
        cmp #PG_NONE
        beq .none
        bcs .line
        sbc #0                  ; carry is clear: 1 less. The name, or how things are
        jmp Tale
.line   sbc #PG_LINE-3          ; carry is set
        jmp Tale
.none   lda #SAY_NONE
        jmp Tell
.halves jsr Voice
        lda fig
        tax
        lda Halves,x            ; the lower half times 8, and the upper
        pha
        and #7
        tax
        lda NameLo,x
        clc
        adc #<Above
        sta one
        lda NameHi,x
        adc #>Above
        sta one+1
        pla
        lsr
        lsr
        lsr
        tax
        lda NameLo,x
        clc
        adc #<Below
        sta two
        lda NameHi,x
        adc #>Below
        sta two+1
        lda #SL_SAY
        sta wslice
        lda #$FF
        sta told
        lda #4
        sta whalf
        rts
NameLo  .byte 0, 24, 48, 72, 96, 120, 144, 168
NameHi  .byte 0, 0, 0, 0, 0, 0, 0, 0

        SUBROUTINE
Tick    lda #5
        ldx #12
        ldy #20
        jmp Noise

        SUBROUTINE
Turn    lda clock               ; solid opens and broken closes, by way of halfway
        cmp #20
        beq .half
        cmp #40
        beq .whole
        cmp #60
        bcc .r
        jsr Paint
        jsr LandOf              ; over the old one, from the top down
        lda #S_AFTER
        jsr Go
        sta page                ; A is 0
        jmp Tale                ; the new name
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
After   jsr Both
        jsr Fresh
        bcc .r
        lda page
        bne .again
        inc page                ; from the name to what it is turning into
        lda #0
        sta clock
        jsr Tick
        lda #2
        jmp Tale
.again  jmp End
.r      rts

; Which figure it is, and what is behind it: the upper three lines choose a sky and
; the lower three a ground.
        SUBROUTINE
Paint   ldx #3
        jsr .half
        sta fig                 ; the upper half, for now
        ldx #0
        jsr .half
        asl
        asl
        asl
        ora fig
        tax
        lda Numbers,x
        sta fig
        rts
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
        lda keep
        rts
Land    .byte $F0, $F2, $22     ; earth
        .byte $60, $62, $64     ; thunder
        .byte $90, $92, $A2     ; water
        .byte $A2, $A4, $B4     ; lake
        .byte $00, $04, $06     ; mountain
        .byte $40, $42, $34     ; fire
        .byte $C0, $C2, $C4     ; wind
        .byte $80, $82, $84     ; heaven
        include "numbers.inc"
        include "heads.inc"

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
        lda #ROOM
        sec
        sbc high,x
        sta keep
        stx third
        lda show,x
        asl
        tax
        lda CoinLo,x
        clc
        adc keep
        sta ptr,y
        lda CoinHi,x
        sta ptr+1,y
        lda CoinLo+1,x
        clc
        adc keep
        sta ptr+2,y
        lda CoinHi+1,x
        sta ptr+3,y
        ldx third
        dex
        bpl .point
        rts
Four    .byte 0, 4, 8
Later   .byte 0, 2, 5
Late    .byte 20, 10, 0
Path    .byte 4, 7, 9, 12, 14, 16, 17, 18, 19, 19, 20, 20, 20, 19, 19, 18, 17, 16, 14, 12, 9, 7, 4, 2, 0, 1, 2, 0
        include "coin_at.inc"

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
        bcs .set
        inx
        cpx count
        beq .new
        dex
        jmp .set
.new    dex
        lda #$0E
        bne .set                ; always
.not    cpy #S_TURN
        beq .may
        cpy #S_READ
        bne .set
        ldy page                ; reading about one line: that one glows, and the rest are dim
        cpy #PG_LINE
        bcc .may
        lda #$16
        stx keep
        dey
        dey
        dey
        dey
        cpy keep
        bne .set
        beq .glow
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
