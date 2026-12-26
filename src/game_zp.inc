; The program's variables, from the kit's ROOMZP. Six more sit in the kit's
; multiply pointers, which nothing uses in a cartridge with KIT_NO_MULTIPLY.
one     = pSL                   ; two bytes: the first line of words on the screen
two     = pSH                   ; and the second,
wslice  = pDL                   ; the slice they are in,
whalf   = pDL+1                 ; and how many halves of them are still to draw

rnd     ds 4                    ; 32 bits, never 0
state   ds 1
clock   ds 1                    ; frames since the state began, up to 255
count   ds 1                    ; lines so far
lines   ds 6                    ; 6 to 9, the bottom one first. 0 is not thrown yet
style   ds 6                    ; what each bar looks like: 0 none, 1 broken, 2 closing, 3 solid
tint    ds 6                    ; and its colour
ground  ds 6                    ; and what is behind it
faces   ds 3                    ; how each coin landed: 0 heads, 1 tails
high    ds 3                    ; how far up each is, 0 to 20
show    ds 3                    ; which picture of it, 0 to 4
ptr     ds 12
held    ds 1                    ; bit 7 is fire now, bit 6 is fire last time
loud    ds 1                    ; the sound, dying away
keep    ds 1
third   ds 1
fig     ds 1                    ; which figure, 0 to 63
page    ds 1                    ; which page of the reading. From PG_LINE up, the line it is about
