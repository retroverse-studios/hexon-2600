; The program's variables, from the kit's ROOMZP. More sit in the kit's
; multiply pointers, which nothing uses in a cartridge with KIT_NO_MULTIPLY.
sptr    = pSL                   ; two bytes: what the QR code's Peek reads
dslice  = pSH                   ; and the slice it reads it from
rows    = pSH+1                 ; the QR code's,
bi      = pDL                   ; and scratch
bj      = pDL+1
bk      = pDH
low     = pDH+1
one     = pSL                   ; two bytes: the first line of words on the screen
two     = pSH                   ; and the second,
wslice  = pDL                   ; the slice they are in,
whalf   = pDL+1                 ; and how many halves of them are still to draw

; What both rooms leave alone.
rnd     ds 4                    ; 32 bits, never 0
state   ds 1
voice   ds 1                    ; whose words: 0 warm, 1 funny, 2 serious
cast    ds 6                    ; the lines as they were thrown, 6 to 9, the bottom one first
loud    ds 1                    ; the sound, dying away
view    ds 1                    ; what is over the bars: 0 the coins, 1 a landscape
ink     ds 2                    ; the colours of the two lines of words: the lower, and the upper

; The game's.
ROOM0
clock   ds 1                    ; frames since the state began, up to 255
count   ds 1                    ; lines so far
lines   ds 6                    ; 6 to 9, the bottom one first. 0 is not thrown yet
style   ds 6                    ; what each bar looks like: 0 none, 1 broken, 2 closing, 3 solid
tint    ds 6                    ; and its colour
ground  ds 6                    ; and what is behind it
faces   ds 3                    ; how each coin landed: 0 heads, 1 tails
high    ds 3                    ; how far up each is, 0 to 20
show    ds 3                    ; which picture of it, 0 to 4
ptr     ds 12                   ; the coins' pictures. After the screen is drawn, a line of a landscape
held    ds 1                    ; bit 7 is fire now, bit 6 is fire last time
keep    ds 1
third   ds 1
fig     ds 1                    ; which figure, 0 to 63
page    ds 1                    ; which page of the reading. From PG_LINE up, the line it is about
told    ds 1                    ; which of the figure's own pages is up, 0 to 8, or over 127 if none is
idle    ds 1                    ; how long nobody has touched it
artp    ds 2                    ; the landscape being fetched: where from,
artsl   ds 1                    ; in which slice,
artln   ds 1                    ; and how many lines are left, 48 to 0
ROOM0_END

; The QR code's.
        org ROOM0
qec     ds 26                   ; the correction bytes; before that, the reading's digits
qstep   ds 1                    ; what to do next
qi      ds 1                    ; how far it has got
qready  ds 1                    ; 1: there is a code to show
qk      ds 1                    ; the byte of the message
qb      ds 1                    ; and its bits, as they go
qv      ds 6                    ; the bytes that change
qmask   ds 1                    ; the dots of a byte to turn over
ROOM1_END
        IF ROOM1_END > ROOM0_END
            ECHO "the QR code has more variables than the game"
            ERR
        ENDIF
        org ROOM0_END
